#!/usr/bin/env python3
"""Download or update maps in a Linux MATRiX installation's Resource Center."""
import argparse
import datetime
import fcntl
import hashlib
import http.client
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile
import time
from urllib import error, request

ROOT = "https://zskj-infra.bj.bcebos.com/matrix/v2/opensource/Linux/"
COOK = "560aae613935aea7fe5a40648cd1cb0557b1936f7da10a40a631530aa680c3a9"
MIB = 1024 * 1024


class Direct(request.HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(4 * MIB), b""):
            h.update(block)
    return h.hexdigest()


def local(root, name):
    path = root
    for part in Path(name).parts:
        require(part not in ("..", "/"), "Invalid path")
        path = path / part
        require(not path.is_symlink(), f"Unexpected symlink at {path}")
    return path


def read(path, default):
    return json.loads(path.read_bytes()) if path.is_file() else default


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as f:
        tmp = Path(f.name)
        try:
            f.write(data)
            f.flush()
            os.fsync(f.fileno())
            tmp.replace(path)
        finally:
            tmp.unlink(missing_ok=True)


def get(relative, interval=None):
    headers = {"Accept-Encoding": "identity", "Cache-Control": "no-cache"}
    if interval:
        headers["Range"] = "bytes=" + interval.split("/")[0]
    for attempt in range(3):
        try:
            req = request.Request(ROOT + relative, headers=headers)
            with request.build_opener(Direct()).open(req, timeout=40) as res:
                if interval:
                    require(res.status == 206 and res.headers.get("Content-Range") == "bytes " + interval,
                            "Server returned the wrong byte range")
                    lo, hi = map(int, interval.split("/")[0].split("-"))
                    data = res.read(hi - lo + 2)
                    if len(data) != hi - lo + 1:
                        raise EOFError("Incomplete range")
                else:
                    require(res.status == 200, "Incomplete metadata")
                    data = res.read(8 * MIB + 1)
                    require(len(data) <= 8 * MIB, "Metadata too large")
                return data
        except error.HTTPError as exc:
            exc.close()
            if exc.code not in (408, 429, 500, 502, 503, 504) or attempt == 2:
                raise
        except (OSError, http.client.HTTPException, EOFError):
            if attempt == 2:
                raise
        time.sleep(2 ** attempt)


def version(s):
    require(re.fullmatch(r"\d+\.\d+\.\d+", s), "Invalid version")
    return tuple(map(int, s.split(".")))


def catalogue(index, floor, runtime):
    require(index["schema"] == 1 and index["platform"] == "Linux" and index["edition"] == "opensource",
            "Wrong map catalogue")
    require(type(index["generation"]) is int and index["generation"] >= max(6, floor), "Stale catalogue")
    require(index["runtime"]["cook_id"] == COOK, "This catalogue requires a different Base")
    entries = {}
    for row in index["packages"]:
        if row.get("kind") != "map":
            continue
        name = row["id"]
        require(row["is_open_source"] is True and re.fullmatch("[A-Za-z0-9_]+", name)
                and name.casefold() not in entries, "Invalid or duplicate map")
        choices = []
        for r in [row] + row.get("previous", []):
            req = r["requires"]
            if req["cook_id"] != COOK or req.get("packages") or not req["runtime"].startswith(">="):
                continue
            if version(req["runtime"][2:]) > runtime:
                continue
            rev = r["revision"]
            require(type(rev) is int and rev > 0 and type(r["size"]) is int and r["size"] > 0
                    and r["manifest"] == f"packages/map/{name}/{rev}.json"
                    and re.fullmatch("[0-9a-f]{64}", r["manifest_sha256"]), "Bad map revision")
            choices.append(r)
        if choices:
            entries[name.casefold()] = name, max(choices, key=lambda r: r["revision"])
    require(entries, "No compatible maps")
    return entries


def manifest(name, row):
    data = get(row["manifest"])
    require(hashlib.sha256(data).hexdigest() == row["manifest_sha256"], f"Manifest checksum failed for {name}")
    m = json.loads(data)
    require(m["schema"] == 1 and m["kind"] == "map" and m["id"] == name and m["is_open_source"] is True
            and m["edition"] == "opensource" and m["platform"] == "Linux" and m["requires"] == row["requires"]
            and m["revision"] == row["revision"] and len(m["files"]) == 1, f"Manifest mismatch for {name}")
    f = m["files"][0]
    h = f["sha256"]
    require(re.fullmatch("[0-9a-f]{64}", h) and f["path"] == name + "Bundle.pak"
            and f["type"] == "pak" and f["size"] == row["size"]
            and f["object"] == f"objects/{h[:2]}/{h}.pak", f"Unexpected file for {name}")
    return data, f


def matches(path, f):
    return path.is_file() and path.stat().st_size == f["size"] and sha(path) == f["sha256"]


def transfer(stage, f, source):
    total = f["size"]
    offset = stage.stat().st_size if stage.exists() else 0
    require(offset <= total, f"Oversized partial file at {stage}")
    if source:
        require(matches(source, f), f"Incompatible local file {source}")
    require(shutil.disk_usage(stage.parent).free >= total - offset + 64 * MIB, "Not enough space")
    with stage.open("ab") as output:
        require(os.fstat(output.fileno()).st_nlink == 1, "Unexpected linked partial file")
        if source:
            with source.open("rb") as src:
                src.seek(offset)
                shutil.copyfileobj(src, output, 4 * MIB)
        else:
            while offset < total:
                stop = min(offset + 8 * MIB, total) - 1
                block = get(f["object"], f"{offset}-{stop}/{total}")
                require(len(block) == stop - offset + 1, "Incomplete block")
                output.write(block)
                offset += len(block)
                print(f"\r{f['path']}  {100 * offset / total:.1f}%", end="", file=sys.stderr, flush=True)
            print(file=sys.stderr)
        output.flush()
        os.fsync(output.fileno())
    if not matches(stage, f):
        stage.unlink()
        raise ValueError("Map checksum failed. Rerun to retry from the beginning.")


def install(saved, records, name, row, source, binary):
    raw, f = manifest(name, row)
    rev = row["revision"]
    dest = local(saved, f"Packages/map/{name}/{rev}")
    dest.mkdir(parents=True, exist_ok=True)
    target = local(dest, f["path"])
    pending = local(dest, f["sha256"] + ".partial")
    needs_file = not matches(target, f)
    if needs_file:
        transfer(pending, f, local(source, f["path"]) if source else None)
    stopped(binary)
    registry = local(saved, "ResourceCenter/installed.json")
    require(read(registry, {"packages": []}) == records, "Installed maps changed. Rerun to refresh.")
    if needs_file:
        pending.replace(target)
    save(local(dest, "package.json"), raw)
    item = dict(kind="map", id=name, revision=rev, installed_utc=datetime.datetime.now(
        datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), files=[
            {k: f[k] for k in ("path", "type", "sha256")}])
    current = records["packages"]
    records["packages"] = [p for p in current if (p["kind"], p["id"]) != ("map", name)] + [item]
    save(registry, json.dumps(records, indent=2).encode())


def stopped(binary):
    for exe in Path("/proc").glob("[0-9]*/exe"):
        try:
            if exe.samefile(binary):
                raise ValueError("Close the simulator before installing maps")
        except OSError:
            continue


def run(args):
    root = args.root.resolve(strict=True)
    build = read(root / "RELEASE_BUILD.json", {})
    require(build.get("edition") == "opensource" and build.get("cook_id") == COOK
            and build["platform"].startswith("Linux"), "Run this tool from the Linux open-source Base")
    runtime = version(build["version"])
    project = root / "UeSim"
    h = hashlib.sha256()
    for p in sorted((project / "Content/Paks").glob("*.pak")):
        h.update(f"{p.name.lower()}:{p.stat().st_size}\n".encode())
    require(h.hexdigest() == COOK, "Base PAK fingerprint mismatch")
    saved = local(root, "UeSim/Saved")
    rc = local(saved, "ResourceCenter")
    rc.mkdir(parents=True, exist_ok=True)
    with local(rc, "online-maps.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        generation_file = local(rc, "online-generation.json")
        state = read(local(rc, "state.json"), {})
        floor = max(state.get("accepted_generation", 0), read(generation_file, 0))
        index = json.loads(get("index.json"))
        entries = catalogue(index, floor, runtime)
        records = read(local(rc, "installed.json"), {"packages": []})
        installed = {p["id"]: p for p in records["packages"] if p["kind"] == "map"}
        require(len(installed) == sum(p["kind"] == "map" for p in records["packages"]),
                "Duplicate map in local registry")
        unknown = [n for n in args.maps if n.casefold() not in entries]
        require(not unknown, "Unknown map IDs: " + ", ".join(unknown))
        current = index["runtime"]["current"]
        summary = dict(version=build["version"], latest=current, generation=index["generation"],
                       program_update=version(current) > runtime, maps=[], download_bytes=0)
        chosen = set(n.casefold() for n in args.maps)
        todo = []
        for key, (name, row) in entries.items():
            if chosen and key not in chosen:
                continue
            rev = row["revision"]
            old = installed.get(name, {}).get("revision", 0)
            status = "available"
            if old > rev:
                status = "newer-local"
            elif old == rev:
                target = local(saved, f"Packages/map/{name}/{rev}/{name}Bundle.pak")
                ok = target.is_file() and target.stat().st_size == row["size"]
                if ok and args.verify:
                    raw, f = manifest(name, row)
                    info = local(target.parent, "package.json")
                    expected = [{k: f[k] for k in ("path", "type", "sha256")}]
                    ok = (installed[name].get("files") == expected and info.is_file()
                          and info.read_bytes() == raw and matches(target, f))
                status = "installed" if ok else "repair"
            elif old:
                status = "update"
            selected = (args.all or key in chosen or args.updates and old > 0)
            if selected and status in ("available", "update", "repair"):
                todo.append((name, row))
                if args.source is None:
                    summary["download_bytes"] += row["size"]
            summary["maps"].append(dict(id=name, revision=rev, bytes=row["size"], status=status))
        if todo and not args.dry_run:
            binary = project / "Binaries/Linux/UeSim-Linux-Shipping"
            require(binary.is_file(), "Missing runtime")
            stopped(binary)
            save(generation_file, json.dumps(index["generation"]).encode())
            for name, row in todo:
                install(saved, records, name, row, args.source, binary)
                next(r for r in summary["maps"] if r["id"] == name)["status"] = "installed"
        return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--list", action="store_true", help="List online maps (default)")
    action.add_argument("--check", action="store_true", help="Check program and map versions")
    action.add_argument("--all", action="store_true", help="Install all compatible maps")
    action.add_argument("--updates", action="store_true", help="Update previously registered maps only")
    parser.add_argument("--dry-run", action="store_true", help="Preview without installing")
    parser.add_argument("--verify", action="store_true", help="Check installed files against online SHA-256")
    parser.add_argument("--from-dir", dest="source", type=Path, help="Reuse PAKs with online metadata")
    parser.add_argument("--json", action="store_true")
    parser.add_argument("maps", nargs="*")
    args = parser.parse_args()
    if args.maps and (args.list or args.check or args.all or args.updates):
        parser.error("Select map IDs or a single action")
    try:
        info = run(args)
        if args.json:
            print(json.dumps(info))
        else:
            print(f"MATRiX {info['version']}  |  Online {info['latest']}  |  {len(info['maps'])} maps")
            for row in info["maps"]:
                print(f"{row['id']:<30} r{row['revision']}   {row['bytes']/MIB:9.1f} MiB   {row['status']}")
            if args.dry_run:
                print(f"Download up to {info['download_bytes']/MIB:.1f} MiB")
            if info["program_update"]:
                print("A new Base is available. See https://github.com/zsibot/matrix#quick-start")
        return 0
    except (OSError, ValueError, EOFError, KeyError, TypeError, AttributeError, http.client.HTTPException) as exc:
        print(f"Map service error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
