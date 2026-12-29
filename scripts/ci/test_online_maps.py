"""Offline regression tests for the optional Linux map client."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "online_maps", Path(__file__).resolve().parents[2] / "Tools/online_maps.py")
client = importlib.util.module_from_spec(spec)
spec.loader.exec_module(client)


class MapClientTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.saved = self.root / "UeSim/Saved"
        self.maps = self.saved / "Packages/map/Example"
        exe = self.root / "UeSim/Binaries/Linux/UeSim-Linux-Shipping"
        exe.parent.mkdir(parents=True)
        exe.touch()
        cook = patch.object(client, "COOK", hashlib.sha256(b"").hexdigest())
        cook.start()
        self.addCleanup(cook.stop)
        self.base = dict(version="1.6.0", platform="Linux", edition="opensource", cook_id=client.COOK)
        (self.root / "RELEASE_BUILD.json").write_text(json.dumps(self.base))
        self.index = dict(schema=1, generation=6, platform="Linux", edition="opensource",
                          runtime=dict(current="1.6.0", cook_id=client.COOK))
        self.ranges = []
        self.publish(1, b"original")
        net = patch.object(client, "get", self.get)
        net.start()
        self.addCleanup(net.stop)

    def publish(self, rev, data):
        self.data = data
        digest = hashlib.sha256(data).hexdigest()
        info = dict(kind="map", id="Example", revision=rev, is_open_source=True,
                    requires=dict(cook_id=client.COOK, runtime=">=1.6.0"))
        self.file = dict(path="ExampleBundle.pak", type="pak", sha256=digest, size=len(data),
                         object=f"objects/{digest[:2]}/{digest}.pak")
        self.manifest = json.dumps(dict(info, schema=1, platform="Linux", edition="opensource",
                                        files=[self.file])).encode()
        self.index["packages"] = [dict(info, size=len(data), manifest=f"packages/map/Example/{rev}.json",
                                       manifest_sha256=hashlib.sha256(self.manifest).hexdigest())]

    def get(self, path, interval=None):
        if path == "index.json":
            return json.dumps(self.index).encode()
        if path == self.index["packages"][0]["manifest"]:
            return self.manifest
        self.assertEqual(path, self.file["object"])
        self.ranges.append(interval)
        lo, hi = map(int, interval.split("/")[0].split("-"))
        return self.data[lo:hi + 1]

    def call(self, **args):
        defaults = dict(root=self.root, maps=[], all=False, updates=False, source=None,
                        dry_run=False, verify=True)
        return client.run(argparse.Namespace(**{**defaults, **args}))

    def test_update_only_registered_and_repair(self):
        self.assertEqual(self.call(updates=True)["download_bytes"], 0)
        self.call(maps=["example"])
        self.assertEqual(self.call(updates=True)["download_bytes"], 0)
        self.publish(2, b"revised")
        self.assertEqual(self.call(updates=True, dry_run=True)["maps"][0]["status"], "update")
        self.assertFalse((self.maps / "2").exists())
        self.call(updates=True)
        target = self.maps / "2/ExampleBundle.pak"
        target.write_bytes(b"altered")
        self.assertEqual(self.call()["maps"][0]["status"], "repair")
        self.call(updates=True)
        self.assertEqual(target.read_bytes(), b"revised")
        self.publish(1, b"original")
        self.assertEqual(self.call(all=True)["maps"][0]["status"], "newer-local")

    def test_incompatible_and_stale_catalogues(self):
        self.index["generation"] = 7
        self.call(all=True)
        for key, value in (("generation", 6), ("edition", "other"), ("platform", "other")):
            with self.subTest(key=key), patch.dict(self.index, {key: value}):
                with self.assertRaises(ValueError):
                    self.call()
        self.index["runtime"]["cook_id"] = "other"
        with self.assertRaises(ValueError):
            self.call()

    def test_bad_sha_keeps_existing_installation(self):
        self.call(all=True)
        registry = self.saved / "ResourceCenter/installed.json"
        before = registry.read_bytes()
        self.publish(2, b"revised")
        self.data = b"altered"
        with self.assertRaisesRegex(ValueError, "checksum"):
            self.call(updates=True)
        self.assertEqual(registry.read_bytes(), before)
        self.assertEqual((self.maps / "1/ExampleBundle.pak").read_bytes(), b"original")
        self.manifest += b" "
        with self.assertRaisesRegex(ValueError, "Manifest checksum"):
            self.call(updates=True)

    def test_resume_and_local_reuse(self):
        pending = self.maps / "1" / (self.file["sha256"] + ".partial")
        pending.parent.mkdir(parents=True)
        pending.write_bytes(b"ori")
        self.call(all=True)
        self.assertEqual(self.ranges, ["3-7/8"])
        self.publish(2, b"revised")
        (self.root / self.file["path"]).write_bytes(self.data)
        self.call(updates=True, source=self.root)
        self.assertEqual(self.ranges, ["3-7/8"])
        self.assertEqual(self.call()["maps"][0]["status"], "installed")

    def test_reject_paths_and_mismatched_editions(self):
        row = self.index["packages"][0]
        for key, value in (("id", "../Example"), ("is_open_source", False),
                           ("manifest", "../Example.json")):
            with self.subTest(key=key), patch.dict(row, {key: value}):
                with self.assertRaises(ValueError):
                    self.call(all=True)
        self.assertFalse(self.maps.exists())


if __name__ == "__main__":
    unittest.main()
