#!/usr/bin/env python3
"""Assemble and verify a Linux MATRiX release using its own previous edition."""

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import sys
import tarfile
import tempfile


VERSION = re.compile(r'(?:v)?([0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z]+(?:[.-][0-9A-Za-z]+)*)?)\Z')
UAT_MANIFESTS = ('Manifest_DebugFiles_Linux.txt', 'Manifest_NonUFSFiles_Linux.txt', 'Manifest_UFSFiles_Linux.txt')
BUILD = 'RELEASE_BUILD.json'
BINARIES = Path('UeSim/Binaries/Linux')
COPY_BLOCK = 4 * 1024**2


def sha256(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def version_of(value):
    match = VERSION.fullmatch(value)
    if not match:
        raise ValueError(f'Invalid release version: {value}')
    return match[1]


def runtime_path(root):
    matches = [path for path in (root, root / 'Linux')
               if all((path / folder).is_dir() for folder in ('Engine', 'UeSim'))]
    if len(matches) != 1:
        raise ValueError(f'Expected one Linux runtime under {root}')
    return matches[0]


def is_elf(path):
    with path.open('rb') as stream:
        return stream.read(4) == b'\x7fELF'


def needs_execute(path, build, name):
    if name in (build['launcher'], build['executable']) or path.suffix == '.sh' or path.stat().st_mode & stat.S_IXUSR:
        return True
    with path.open('rb') as stream:
        return stream.read(4).startswith((b'#!', b'\x7fELF'))


def runtime_binary(runtime, config):
    specific = runtime / BINARIES / f'UeSim-Linux-{config}'
    for candidate in (specific, runtime / BINARIES / 'UeSim'):
        if candidate.is_file() and is_elf(candidate):
            return candidate
    raise ValueError(f'Expected a Linux {config} ELF executable under {runtime / BINARIES}')


def copy_checked(root):
    def copy(source, target):
        resolved = Path(source).resolve(strict=True)
        if not resolved.is_relative_to(root):
            raise ValueError(f'Package file points outside its source: {source}')
        return shutil.copy2(resolved, target)
    return copy


def exclude_links(parent, names):
    for name in names:
        path = Path(parent) / name
        if path.is_dir() and (path.is_symlink() or path.is_junction()):
            raise ValueError(f'Use a self-contained source without linked directories: {path}')
    return [name for name in names if name in ('__pycache__', '.base-release-analysis') or name.endswith('.pyc')]


@contextmanager
def template_root(template, workspace):
    if template.is_dir():
        yield template
        return
    if not template.is_file() or not template.name.endswith('.tar.gz'):
        raise ValueError('Template must be an extracted directory or a .tar.gz release')
    with tempfile.TemporaryDirectory(dir=workspace) as work:
        extracted = Path(work)
        with tarfile.open(template, 'r:gz') as tar:
            tar.extractall(extracted, filter='data')
            for entry in tar.getmembers():
                if not entry.issym():
                    continue
                name = tarfile.data_filter(entry, extracted).name
                path = extracted.joinpath(*PurePosixPath(name).parts)
                if not path.is_file() and not path.is_symlink():
                    raise ValueError(f'The old archive link did not extract as a file: {name}. Use a template with the link materialized')
        roots = list(extracted.iterdir())
        yield roots[0] if len(roots) == 1 and roots[0].is_dir() else extracted


def copy_release(template, ue_stage, output, edition, version, config):
    old_runtime = runtime_path(template)
    new_runtime = runtime_path(ue_stage)
    new_binary = runtime_binary(new_runtime, config)
    previous = template / BUILD
    if previous.is_file():
        old_build = json.loads(previous.read_bytes())
        if old_build.get('edition') and old_build['edition'] != edition:
            raise ValueError('The old template identifies itself as a different edition')

    def ignore(parent, names):
        ignored = set(exclude_links(parent, names))
        if Path(parent) == template:
            ignored.update({'DLC', 'DLCs', 'Saved', BUILD, 'release.json', '.git', '.venv'})
            ignored.update(name for name in names if name.endswith(('.tar.gz', '.tar.gz.part', '.tar.gz.sha256')))
        if Path(parent) == old_runtime:
            ignored.update({'Engine', 'UeSim', 'Saved', *UAT_MANIFESTS})
        return ignored

    shutil.copytree(template, output, ignore=ignore, copy_function=copy_checked(template))
    target_runtime = output / old_runtime.relative_to(template)

    def ignore_runtime(parent, names):
        ignored = exclude_links(parent, names)
        if Path(parent) == new_runtime / 'UeSim':
            ignored += ['Saved', 'Intermediate']
        return ignored

    for name in ('Engine', 'UeSim'):
        shutil.copytree(new_runtime / name, target_runtime / name, ignore=ignore_runtime, copy_function=copy_checked(ue_stage))
    for name in (*UAT_MANIFESTS, 'NOTICES.txt'):
        if (new_runtime / name).is_file():
            copy_checked(ue_stage)(new_runtime / name, target_runtime / name)

    if not (target_runtime / 'UeSim.sh').is_file() and (new_runtime / 'UeSim.sh').is_file():
        copy_checked(ue_stage)(new_runtime / 'UeSim.sh', target_runtime / 'UeSim.sh')
    for launcher in dict.fromkeys((output / 'UeSim.sh', output / 'run_sim.sh', target_runtime / 'UeSim.sh', target_runtime / 'run_sim.sh')):
        if launcher.is_file():
            content = launcher.read_text(encoding='utf-8-sig')
            content = re.sub(r'(?<=Binaries/Linux/)UeSim(?:-Linux-(?:Shipping|Development))?(?=[\s"\'\)\};]|$)',
                             new_binary.name, content)
            launcher.write_text(content, encoding='utf-8', newline='\n')
    launchers = [path.relative_to(output).as_posix() for path in dict.fromkeys(
        (output / 'UeSim.sh', output / 'run_sim.sh', target_runtime / 'UeSim.sh', target_runtime / 'run_sim.sh')) if path.is_file()]
    if not launchers:
        raise ValueError('Expected UeSim.sh or run_sim.sh in the template or UAT output')

    binary = target_runtime / new_binary.relative_to(new_runtime)
    runtime_sha = sha256(binary)
    now = datetime.now(timezone.utc)
    build = dict(version=version, edition=edition, platform='Linux', configuration=config,
                 packaged_at=now.isoformat(), build_id=f'{now:%Y%m%dT%H%M%SZ}-{runtime_sha[:8]}',
                 executable=binary.relative_to(output).as_posix(), launcher=launchers[0], runtime_sha256=runtime_sha)
    model_config = target_runtime / 'UeSim/Content/model/config/config.json'
    if model_config.is_file():
        build['config_sha256'] = sha256(model_config)
        robot = json.loads(model_config.read_text(encoding='utf-8-sig')).get('robot', {})
        if isinstance(robot.get('mujoco_model'), str):
            build['default_model'] = PurePosixPath(robot['mujoco_model'].replace('\\', '/')).stem
        for key in ('inside_mc', 'sensor_sync_mode'):
            if isinstance(robot.get(key), bool):
                build[key] = robot[key]
        sensors = robot.get('sensors')
        if isinstance(sensors, dict):
            build['default_sensor_types'] = sorted({item['sensor_type'] for item in sensors.values()
                                                    if isinstance(item, dict) and isinstance(item.get('sensor_type'), str)})
    (output / BUILD).write_text(json.dumps(build, indent=2) + '\n', encoding='utf-8', newline='\n')
    return build


def prepare(template, ue_stage, output, edition, version, config):
    for source in (template, ue_stage):
        if output.is_relative_to(source) or source.is_relative_to(output):
            raise ValueError('Use a new output directory outside both source trees')
    if output.exists():
        raise FileExistsError(f'Output already exists: {output}')
    output.parent.mkdir(parents=True, exist_ok=True)
    with template_root(template, output.parent) as template:
        with tempfile.TemporaryDirectory(dir=output.parent) as workspace:
            pending = Path(workspace) / 'release'
            build = copy_release(template, ue_stage, pending, edition, version, config)
            pending.rename(output)
    return build


def validated_stage(stage):
    build = json.loads((stage / BUILD).read_bytes())
    if (build['platform'], build['edition']) not in (('Linux', 'opensource'), ('Linux', 'internal')):
        raise ValueError('Expected a Linux MATRiX release stage')
    binary = runtime_binary(runtime_path(stage), build['configuration'])
    if binary.relative_to(stage).as_posix() != build['executable'] or sha256(binary) != build['runtime_sha256']:
        raise ValueError('The staged executable differs from RELEASE_BUILD.json')
    launcher = (stage / build['launcher']).resolve()
    if not launcher.is_relative_to(stage) or not launcher.is_file():
        raise ValueError('The staged launcher is missing')
    config = runtime_path(stage) / 'UeSim/Content/model/config/config.json'
    if 'config_sha256' in build and sha256(config) != build['config_sha256']:
        raise ValueError('The staged default configuration differs from RELEASE_BUILD.json. Prepare again with the intended UAT output')
    return build


def release_items(stage):
    excluded = {'.base-release-analysis', '__pycache__'}
    for path in stage.rglob('*'):
        relative = path.relative_to(stage)
        if excluded.intersection(relative.parts) or path.suffix == '.pyc':
            continue
        if path.is_symlink() or path.is_junction():
            raise ValueError(f'Staged package still contains a link: {path}')
        if path.is_dir() or path.is_file():
            yield relative.as_posix(), path


def seal(stage, archive, archive_root):
    build = validated_stage(stage)
    checksum = archive.with_name(archive.name + '.sha256')
    if not archive.name.endswith('.tar.gz') or archive.is_relative_to(stage):
        raise ValueError('Choose a .tar.gz output outside the staging directory')
    if archive.exists() or checksum.exists():
        raise FileExistsError('Archive or checksum already exists')
    archive.parent.mkdir(parents=True, exist_ok=True)
    prefix = '' if archive_root == 'flat' else 'MATRiX_v' + version_of(build['version'])
    items = dict(release_items(stage))
    with tempfile.TemporaryDirectory(dir=archive.parent) as work:
        pending = Path(work) / archive.name
        with tarfile.open(pending, 'w:gz', compresslevel=1) as tar:
            if prefix:
                root_entry = tarfile.TarInfo(prefix)
                root_entry.type = tarfile.DIRTYPE
                root_entry.mode = 0o755
                tar.addfile(root_entry)
            for name, source in sorted(items.items()):
                relative = f'{prefix}/{name}' if prefix else name
                entry = tar.gettarinfo(str(source), arcname=relative)
                executable = entry.isdir() or needs_execute(source, build, name)
                entry.mode = 0o755 if executable else 0o644
                entry.uid = entry.gid = 0
                entry.uname = entry.gname = ''
                if entry.isdir():
                    tar.addfile(entry)
                else:
                    with source.open('rb') as stream:
                        tar.addfile(entry, stream)
        digest = sha256(pending)
        pending_sum = Path(work) / checksum.name
        pending_sum.write_text(f'{digest}  {archive.name}\n', encoding='ascii', newline='\n')
        pending.rename(archive)
        pending_sum.rename(checksum)
    return {'archive': str(archive), 'sha256': digest, 'size': archive.stat().st_size,
            'files': sum(path.is_file() for path in items.values())}


def verify(stage, archive, file_digests=None):
    build = validated_stage(stage)
    expected = dict(release_items(stage))
    seen = set()
    prefix = 'MATRiX_v' + version_of(build['version'])
    with tarfile.open(archive, 'r|gz') as tar:
        wrapped = None
        for entry in tar:
            path = PurePosixPath(entry.name)
            if path.is_absolute() or '..' in path.parts:
                raise ValueError(f'Unexpected archive path: {entry.name}')
            if not path.parts or not (entry.isdir() or entry.isfile()):
                raise ValueError(f'Unexpected member: {entry.name}')
            if wrapped is None:
                wrapped = path.parts[0] == prefix
            if wrapped and path.as_posix() == prefix and entry.isdir():
                continue
            name = path.relative_to(prefix).as_posix() if wrapped else path.as_posix()
            if name not in expected or name in seen:
                raise ValueError(f'Unexpected or duplicate archive file: {name}')
            if entry.isdir() != expected[name].is_dir():
                raise ValueError(f'Unexpected archive member type: {name}')
            seen.add(name)
            if entry.isdir():
                continue
            if needs_execute(expected[name], build, name) and not entry.mode & stat.S_IXUSR:
                raise ValueError(f'Archive member is missing Linux execute permission: {name}')
            with tar.extractfile(entry) as stream:
                digest = hashlib.file_digest(stream, 'sha256').hexdigest()
            if digest != sha256(expected[name]):
                raise ValueError(f'Archive differs from the staged file: {name}')
            if file_digests is not None:
                file_digests[name] = digest
    if seen != expected.keys():
        raise ValueError(f'Archive omitted {len(expected.keys() - seen)} staged entries')
    archive_sha = sha256(archive)
    sidecar = archive.with_name(archive.name + '.sha256')
    if sidecar.read_text(encoding='ascii').split() != [archive_sha, archive.name]:
        raise ValueError('Archive checksum does not match its sidecar')
    return {'archive': str(archive), 'sha256': archive_sha, 'size': archive.stat().st_size,
            'files': sum(path.is_file() for path in expected.values())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='operation', required=True)
    prep = commands.add_parser('prepare', help='Stage an independent copy for documentation edits')
    for option in ('template', 'ue-stage', 'output'):
        prep.add_argument('--' + option, required=True, type=Path)
    prep.add_argument('--edition', required=True, choices=('internal', 'opensource'))
    prep.add_argument('--version', required=True, type=version_of)
    prep.add_argument('--config', choices=('Shipping', 'Development'), default='Shipping')
    for name in ('seal', 'verify'):
        command = commands.add_parser(name)
        command.add_argument('--stage', required=True, type=Path)
        command.add_argument('--archive', required=True, type=Path)
        if name == 'seal':
            command.add_argument('--archive-root', choices=('named', 'flat'), default='named')
    args = parser.parse_args()
    try:
        if args.operation == 'prepare':
            answer = prepare(args.template.resolve(), args.ue_stage.resolve(), args.output.resolve(), args.edition,
                             args.version, args.config)
        elif args.operation == 'seal':
            answer = seal(args.stage.resolve(), args.archive.resolve(), args.archive_root)
        else:
            answer = verify(args.stage.resolve(), args.archive.resolve())
        print(json.dumps(answer, ensure_ascii=False, indent=2))
    except (OSError, ValueError, tarfile.TarError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
