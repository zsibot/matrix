#!/usr/bin/env python3
"""Register an accepted Linux Base in a MATRiX draft or publish it on a bound interface."""

import argparse
from collections import Counter
from contextlib import closing
import hashlib
from ipaddress import IPv4Address
import json
import os
from pathlib import Path
import re
import runpy
import shutil
import socket
import sqlite3
import struct
import subprocess
import sys
import tempfile
from uuid import uuid4

from stage_release import release_items, sha256, validated_stage, verify, version_of


def repo_modules(repo):
    if not (repo / 'Packaging/release_cli.py').is_file():
        raise ValueError(f'Not a MATRiX release workspace: {repo}')
    os.environ['MATRIX_BOS_RELEASE'] = '1'
    sys.path[:0] = [str(repo / 'Packaging/ReleaseWeb'), str(repo / 'Packaging')]


def registry_connection(state):
    return closing(sqlite3.connect((state / 'registry.sqlite3').resolve().as_uri() + '?mode=ro', uri=True))


def register(args):
    from base_release_analysis import atomic_write, compare, snapshot
    from bos import state_directory
    from dlc_tools import base_archive_paks, base_fingerprint
    from server import InstanceLock
    from service import Service, now

    stage, archive = args.stage.resolve(), args.archive.resolve()
    build = validated_stage(stage)
    if build['edition'] != 'opensource':
        raise ValueError('Use an opensource staging directory for BOS')
    sealed_files = {}
    sealed = verify(stage, archive, sealed_files)
    md5 = hashlib.md5()
    with archive.open('rb') as stream:
        for data in iter(lambda: stream.read(4 * 1024**2), b''):
            md5.update(data)

    state = (args.state_dir or state_directory(args.repo)).resolve()
    lock = InstanceLock(args.repo / 'Saved/Packaging/release-web.lock')
    service = None
    try:
        with registry_connection(state) as db:
            if any(json.loads(row[0])['status'] in ('queued', 'running', 'cancelling')
                   for row in db.execute('SELECT data FROM tasks')):
                raise ValueError('Release Web has a queued or running task')
        service = Service(args.repo, state, start=False)
        record = service.get('releases', args.release)
        if (record['edition'], record['platform'], record['config'], version_of(record['version'])) != (
                'opensource', 'Linux', build['configuration'], version_of(build['version'])):
            raise ValueError('The stage and release record have different identities')
        if (record.get('published') or record['status'] in ('publishing', 'publish_failed', 'published')
                or record.get('signed_channel') or record.get('base_release_id')):
            raise ValueError('Register only in an unpublished non-signed Base record')
        if not record.get('base') or not record.get('dlcs'):
            raise ValueError('Build this record’s Base and selected DLCs first')
        service.require_release_target(record)
        directory, base, _ = service.release_paths(record)
        directory, base = directory.resolve(), base.resolve()
        if not directory.is_relative_to(state / 'releases') or not base.is_relative_to(directory):
            raise ValueError('Release Base path is outside the selected record')
        if stage.is_relative_to(directory) or directory.is_relative_to(stage):
            raise ValueError('Use an independent staging directory outside the release record')

        if (record.get('archive') or {}).get('sha256') == sealed['sha256'] and (directory / archive.name).is_file():
            if sha256(directory / archive.name) == sealed['sha256']:
                return {'release': record['id'], 'archive': str(directory / archive.name), 'sha256': sealed['sha256']}

        old_report = json.loads((base / '.base-release-analysis/report.json').read_bytes())
        old_paks = base_archive_paks(base)
        new_paks = base_archive_paks(stage)
        if not old_paks or not new_paks or base_fingerprint(new_paks) != record['base']['fingerprint']:
            raise ValueError('The staged PAK set does not match the release record')
        previous_paks = {p.name: old_report['files'][p.relative_to(base).as_posix()]['sha256'] for p in old_paks}
        if {p.name: sha256(p) for p in new_paks} != previous_paks:
            raise ValueError('The staged PAK bytes differ from the Base used to build the DLCs')

        backup = directory / ('before-matrix-release-' + uuid4().hex[:10])
        destination = directory / archive.name
        sidecar = directory / (archive.name + '.sha256')
        with tempfile.TemporaryDirectory(dir=directory) as work:
            temporary = Path(work)
            candidate = temporary / 'base'
            candidate.mkdir()
            for name, source in sorted(release_items(stage)):
                target = candidate / name
                if source.is_dir():
                    target.mkdir(parents=True, exist_ok=True)
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(source, target)
            files = snapshot(candidate)
            if {name: p['sha256'] for name, p in files.items()} != sealed_files:
                raise ValueError('The staged package changed since the archive was sealed')
            comparison = compare(files, old_report['files'])
            report = dict(old_report, archive=str(base), files=files, file_count=len(files),
                          total_bytes=sum(p['size'] for p in files.values()), created_at=now(), comparison=comparison,
                          extensions=dict(Counter(Path(name).suffix.lower() or '(none)' for name in files)))
            if args.notes_file:
                record['notes'] = args.notes_file.read_text(encoding='utf-8-sig')[:20000]
                report['notes'] = record['notes']
            atomic_write(candidate / '.base-release-analysis/report.json', json.dumps(report, indent=2, ensure_ascii=False))

            candidates = ((archive, destination, sealed['sha256']),
                          (archive.with_name(archive.name + '.sha256'), sidecar, None))
            for source, target, expected in candidates:
                if target.exists():
                    matches = sha256(target) == expected if expected else target.read_bytes() == source.read_bytes()
                    if not matches:
                        raise FileExistsError(f'Found a different local artifact at {target}')
                    continue
                copy = temporary / target.name
                shutil.copy2(source, copy)
                if expected and sha256(copy) != expected:
                    raise ValueError('Archive changed while importing it')
                copy.rename(target)

            base.rename(backup)
            try:
                candidate.rename(base)
                record['base'] = service.base_record({}, record)
                record['archive'] = dict(name=archive.name, size=sealed['size'], sha256=sealed['sha256'],
                                         md5=md5.hexdigest(), created_at=now())
                service.put('releases', record)
            except Exception:
                if base.is_dir():
                    base.rename(candidate)
                backup.rename(base)
                raise
        return {'release': record['id'], 'archive': str(destination), 'sha256': sealed['sha256'], 'previous_base': str(backup)}
    finally:
        if service:
            service.close()
        lock.close()


def get_interface(name, ipv4):
    if os.name == 'nt':
        command = r'''
$name = $env:MATRIX_RELEASE_NIC
$nic = @(Get-NetAdapter -Name $name -ErrorAction Stop | Where-Object Name -eq $name)
if ($nic.Count -ne 1 -or !$nic[0].HardwareInterface -or $nic[0].Status -ne 'Up') { exit 2 }
$addresses = @(Get-NetIPAddress -AddressFamily IPv4 -InterfaceIndex $nic[0].ifIndex |
    Where-Object AddressState -eq Preferred | Select-Object -ExpandProperty IPAddress)
[pscustomobject]@{index=$nic[0].ifIndex; ipv4=$addresses} | ConvertTo-Json -Compress
'''
        raw = subprocess.check_output(['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', command],
                                      env=dict(os.environ, MATRIX_RELEASE_NIC=name))
        info = json.loads(raw.decode('utf-8-sig'))
        index, addresses = info['index'], info['ipv4']
    elif sys.platform.startswith('linux'):
        if Path(name).name != name or not (Path('/sys/class/net') / name / 'device').exists():
            raise ValueError(f'Expected a physical Linux network interface: {name}')
        index = socket.if_nametoindex(name)
        info, = json.loads(subprocess.check_output(['ip', '-j', '-4', 'addr', 'show', 'dev', name]))
        addresses = [row['local'] for row in info['addr_info'] if row['family'] == 'inet' and row['scope'] == 'global']
    else:
        raise ValueError('BOS direct binding supports Windows and Linux publishing hosts')
    address = str(IPv4Address(ipv4)) if ipv4 else next((a for a in addresses if not IPv4Address(a).is_link_local), None)
    if not address or address not in addresses:
        raise ValueError('The chosen physical interface has no usable source IPv4 address')
    return index, address


def publish(args):
    from bos import state_directory

    with registry_connection(args.state_dir or state_directory(args.repo)) as db:
        row = db.execute('SELECT data FROM releases WHERE id=?', (args.release,)).fetchone()
    if not row:
        raise ValueError('The selected Release Web record does not exist')
    record = json.loads(row[0])
    if (record['edition'], record['platform']) != ('opensource', 'Linux'):
        raise ValueError('This BOS command publishes Linux opensource records only')
    index, ip = get_interface(args.interface, args.source_ip)

    def direct(address, timeout=socket._GLOBAL_DEFAULT_TIMEOUT, source_address=None, *, all_errors=False):
        errors = []
        for family, kind, protocol, _, target in socket.getaddrinfo(*address, socket.AF_INET, socket.SOCK_STREAM):
            conn = socket.socket(family, kind, protocol)
            try:
                if timeout is not socket._GLOBAL_DEFAULT_TIMEOUT:
                    conn.settimeout(timeout)
                if os.name == 'nt':
                    conn.setsockopt(socket.IPPROTO_IP, getattr(socket, 'IP_UNICAST_IF', 31), struct.pack('!I', index))
                else:
                    conn.setsockopt(socket.SOL_SOCKET, socket.SO_BINDTODEVICE, args.interface.encode() + b'\0')
                conn.bind((ip, source_address[1] if source_address else 0))
                conn.connect(target)
                return conn
            except OSError as error:
                conn.close()
                errors.append(error)
        if not errors:
            raise OSError(f'No IPv4 endpoint for {address[0]}')
        if all_errors:
            raise ExceptionGroup('Physical interface connection failed', errors)
        raise errors[-1]

    for name in ('http_proxy', 'https_proxy', 'all_proxy', 'HTTP_PROXY', 'HTTPS_PROXY', 'ALL_PROXY'):
        os.environ.pop(name, None)
    os.environ.update(NO_PROXY='*', no_proxy='*')
    socket.create_connection = direct
    print(f'BOS direct connection on {args.interface}, source IPv4 {ip}', flush=True)
    cli = args.repo / 'Packaging/release_cli.py'
    sys.argv = [str(cli), 'publish', '--release', args.release, '--edition', 'opensource', '--platform', 'Linux']
    if args.state_dir:
        sys.argv.extend(('--state-dir', str(args.state_dir.resolve())))
    runpy.run_path(str(cli), run_name='__main__')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='operation', required=True)
    for name in ('register', 'publish'):
        command = commands.add_parser(name)
        command.add_argument('--repo', required=True, type=Path)
        command.add_argument('--release', required=True, help='Release Web record ID')
        command.add_argument('--state-dir', type=Path)
        if name == 'register':
            command.add_argument('--stage', required=True, type=Path)
            command.add_argument('--archive', required=True, type=Path)
            command.add_argument('--notes-file', type=Path)
        else:
            command.add_argument('--interface', required=True)
            command.add_argument('--source-ip')
    args = parser.parse_args()
    if not re.fullmatch('[0-9a-f]{32}', args.release):
        parser.error('Expected a 32-character Release Web record ID')
    args.repo = args.repo.resolve()
    try:
        repo_modules(args.repo)
        if args.operation == 'register':
            print(json.dumps(register(args), ensure_ascii=False, indent=2))
        else:
            publish(args)
    except (OSError, ValueError, sqlite3.Error, subprocess.CalledProcessError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
