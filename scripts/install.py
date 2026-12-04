#!/usr/bin/env python3
"""Install Prompt Forge; optionally migrate a recognized, unmodified legacy copy."""
import argparse
import hashlib
import json
import sys
import tempfile
from pathlib import Path

import package

# Captured from committed v0.1.0 before generating the compatibility alias.
LEGACY_V010 = {
    'LICENSE': '8e51a3d1476cb7497704932e1511fc78c46c12ee900a121907ec178321cf7d28',
    'SKILL.md': '15ad0aa8713027f6ba8d0f3c78c0c2630b4b857375db0d9e4056f3599eb78f71',
    'references/artifact-contracts.md': '49bc2b8a352d75cb4cf4216d7d661b469bb8caf234142b7ee16304b66c311b76',
    'references/skill-forge-handoff.md': '933e13c91922d392a33c04f29a1ed030de18b0353215ee358b104a44908a2038',
    'templates/brief.md': '5aec6b992f94dced5920e766583553c4e612c26ba3fd26917ddb23533b9dfce8',
}


# Exact canonical v0.2.0 manifest; unknown additions or customizations refuse upgrade.
CANONICAL_V020 = {'LICENSE': '8e51a3d1476cb7497704932e1511fc78c46c12ee900a121907ec178321cf7d28', 'SKILL.md': '567dea1703a23a650327930106ab2e5aec4e65d684da9fe85998fc14bf44d006', 'references/skill-forge-handoff.md': '933e13c91922d392a33c04f29a1ed030de18b0353215ee358b104a44908a2038', 'references/artifact-contracts.md': '49bc2b8a352d75cb4cf4216d7d661b469bb8caf234142b7ee16304b66c311b76', 'templates/brief.md': '5aec6b992f94dced5920e766583553c4e612c26ba3fd26917ddb23533b9dfce8'}

# Generated standalone v0.2.0 alias remains a recognized migration source.
ALIAS_V020 = {'LICENSE': '8e51a3d1476cb7497704932e1511fc78c46c12ee900a121907ec178321cf7d28',
 'SKILL.md': '3ee45d77d192aabc67c91374b62480c75fec488125f10fc23b917fdcfef3c589',
 'references/artifact-contracts.md': '49bc2b8a352d75cb4cf4216d7d661b469bb8caf234142b7ee16304b66c311b76',
 'references/skill-forge-handoff.md': '933e13c91922d392a33c04f29a1ed030de18b0353215ee358b104a44908a2038',
 'templates/brief.md': '5aec6b992f94dced5920e766583553c4e612c26ba3fd26917ddb23533b9dfce8'}

# Frozen v0.3.0 manifests, captured before the v0.4.0 routing upgrade.
CANONICAL_V030 = {'LICENSE': '8e51a3d1476cb7497704932e1511fc78c46c12ee900a121907ec178321cf7d28', 'SKILL.md': '527239c38ea5ce0b88585aecdea462ee1f9971f0d3b9b279c50f62217901762a', 'references/artifact-contracts.md': '49bc2b8a352d75cb4cf4216d7d661b469bb8caf234142b7ee16304b66c311b76', 'references/routing-and-companions.md': '6e24a5f7dc41c263576ab9bf8cf05915888fb972f1421c0a5ab32f849bd22c9b', 'references/skill-forge-handoff.md': '933e13c91922d392a33c04f29a1ed030de18b0353215ee358b104a44908a2038', 'resources/recommendation-rule.md': 'e4b3c1256b7c367b378d9bb2049e435c9e7189c84081947779ce78501e5092d7', 'templates/brief.md': '93d77198b064eb881f60523a6d53a19c25d2649049a602f451e182db23090479'}
ALIAS_V030 = {'LICENSE': '8e51a3d1476cb7497704932e1511fc78c46c12ee900a121907ec178321cf7d28', 'SKILL.md': '19a8ef13d5a5ab5f9c710610e994e2d17d76a2b86611f65a330d4288afe7f8a6', 'references/artifact-contracts.md': '49bc2b8a352d75cb4cf4216d7d661b469bb8caf234142b7ee16304b66c311b76', 'references/routing-and-companions.md': '6e24a5f7dc41c263576ab9bf8cf05915888fb972f1421c0a5ab32f849bd22c9b', 'references/skill-forge-handoff.md': '933e13c91922d392a33c04f29a1ed030de18b0353215ee358b104a44908a2038', 'resources/recommendation-rule.md': 'e4b3c1256b7c367b378d9bb2049e435c9e7189c84081947779ce78501e5092d7', 'templates/brief.md': '93d77198b064eb881f60523a6d53a19c25d2649049a602f451e182db23090479'}
# Capture every v0.4.0 file, including the former alias, before granting upgrade.
CANONICAL_V040 = {'LICENSE': '8e51a3d1476cb7497704932e1511fc78c46c12ee900a121907ec178321cf7d28',
 'SKILL.md': '157d40c1e7581f3ea098485ce8fc515b12d71a5ac8d78242ab68be9beb11bf0e',
 'references/artifact-contracts.md': '49bc2b8a352d75cb4cf4216d7d661b469bb8caf234142b7ee16304b66c311b76',
 'references/routing-and-companions.md': 'b45a087977ddc91483f0ca23d6ba7bea72f6e604ebae58338696f95d7243784d',
 'references/skill-forge-handoff.md': 'c469e090eb65c9ec9cd7507aba6b75deb27ca58d5682f70f035995e7d99d0a15',
 'resources/recommendation-rule.md': 'e4b3c1256b7c367b378d9bb2049e435c9e7189c84081947779ce78501e5092d7',
 'templates/brief.md': 'db87f0d96d928232c309c566f0e2ae94def058e2078331b840bbd1f2720925aa'}
ALIAS_V040 = {**CANONICAL_V040, 'SKILL.md': 'ac88478bf512ac5a4ef70c9b61be598b5ed9850d5ae2f9b593947a6d31d232f9'}
# Frozen v0.5.0 manifests, captured from the immutable v0.5.0 release archive.
CANONICAL_V050 = {
    'LICENSE': '8e51a3d1476cb7497704932e1511fc78c46c12ee900a121907ec178321cf7d28',
    'SKILL.md': '8f7527ced4ad8c3a6e6fc05246b5b8d0915f7188a4cb2b1ba7e8a7048a57c6cf',
    'references/artifact-contracts.md': '49bc2b8a352d75cb4cf4216d7d661b469bb8caf234142b7ee16304b66c311b76',
    'references/routing-and-companions.md': 'd98296786debf019b3d3b332162ecacdd124db0d705f14fe4c8bf494914dea4b',
    'references/skill-forge-handoff.md': 'c469e090eb65c9ec9cd7507aba6b75deb27ca58d5682f70f035995e7d99d0a15',
    'resources/recommendation-rule.md': 'e4b3c1256b7c367b378d9bb2049e435c9e7189c84081947779ce78501e5092d7',
    'templates/brief.md': 'db87f0d96d928232c309c566f0e2ae94def058e2078331b840bbd1f2720925aa',
}
ALIAS_V050 = {**CANONICAL_V050, 'SKILL.md': 'c80f733cebd4143ff3dc17ea2198d8ca7bbf44e0e50f786e18e84a61a0d95419'}
RECOGNIZED_CANONICAL = {
    '0.2.0': CANONICAL_V020,
    '0.3.0': CANONICAL_V030,
    '0.4.0': CANONICAL_V040,
    '0.5.0': CANONICAL_V050,
}


def recognized_version(hashes):
    return next((version for version, known in RECOGNIZED_CANONICAL.items() if hashes == known), None)

def byte_hashes(files):
    return {name: hashlib.sha256(data).hexdigest() for name, data in files.items()}


def installed_hashes(directory):
    if directory.is_symlink() or not directory.is_dir():
        return None
    entries = list(directory.rglob('*'))
    if any(p.is_symlink() or (not p.is_file() and not p.is_dir()) for p in entries):
        return None
    return {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in entries if p.is_file()}


def present(path):
    return path.exists() or path.is_symlink()


def refuse(path):
    raise ValueError('Refusing to overwrite customized or unrecognized files at ' + str(path)
                     + '. Make a manual merge into a separate copy of Prompt Forge, '
                     'then move the customized installation outside the skills root before retrying. '
                     'All existing files were preserved.')


def install(root, migrate=False, upgrade=False):
    # Validate the repository before inspecting or changing the installation.
    files = package.canonical_files()
    alias_hashes = byte_hashes(package.alias_files(files))
    canonical_hashes = byte_hashes(files)
    root = root.expanduser().absolute()
    if root.is_symlink():
        raise ValueError('Skills root must not be a symlink: ' + str(root))
    if root.exists() and not root.is_dir():
        raise ValueError('Skills root must be a directory: ' + str(root))
    canonical = root / 'prompt-forge'
    legacy = root / 'adaptive-prompt-builder'
    canonical_present = present(canonical)
    legacy_present = present(legacy)
    previous = installed_hashes(canonical) if canonical_present else None
    needs_upgrade = canonical_present and previous != canonical_hashes
    previous_version = recognized_version(previous)
    if needs_upgrade:
        if previous_version is None:
            refuse(canonical)
        if not upgrade:
            raise ValueError('Recognized v' + previous_version + ' installation: rerun with --upgrade for a verified backup and upgrade')
    if legacy_present:
        if installed_hashes(legacy) not in (LEGACY_V010, ALIAS_V020, ALIAS_V030, ALIAS_V040,
                                            ALIAS_V050, alias_hashes):
            refuse(legacy)
        if not migrate:
            raise ValueError('A recognized legacy installation exists. Run again with --migrate '
                             'to back it up and replace discovery with Prompt Forge.')
    if canonical_present and not legacy_present and not needs_upgrade:
        print('Already installed, unchanged: ' + str(canonical))
        return

    # Prepare a complete copy before any existing directory is moved.
    root.mkdir(parents=True, exist_ok=True)
    backup = None
    upgrade_backup = None
    with tempfile.TemporaryDirectory(prefix='.prompt-forge-stage-', dir=str(root.parent)) as stage:
        staged = Path(stage) / 'prompt-forge'
        staged.mkdir()
        for name, data in files.items():
            path = staged / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        if installed_hashes(staged) != canonical_hashes:
            raise ValueError('Staged installation failed verification')
        if legacy_present or needs_upgrade:
            backups = root.parent / '.prompt-forge-backups'
            if backups.is_symlink() or (backups.exists() and not backups.is_dir()):
                raise ValueError('Backup location must be a real directory: ' + str(backups))
            backups.mkdir(mode=0o700, exist_ok=True)
        try:
            if needs_upgrade:
                upgrade_backup = next_backup(backups, 'prompt-forge-v' + previous_version)
                record = {'root': str(root), 'before': previous, 'after': canonical_hashes}
                record_path = Path(str(upgrade_backup) + '.json')
                with record_path.open('x') as stream:
                    stream.write(json.dumps(record, indent=2) + '\n')
                record_path.chmod(0o600)
                canonical.rename(upgrade_backup)
            if legacy_present:
                backup = next_backup(backups, 'adaptive-prompt-builder')
                legacy.rename(backup)
            if not canonical_present or needs_upgrade:
                staged.rename(canonical)
        except OSError:
            if upgrade_backup is not None and upgrade_backup.is_dir() and not present(canonical):
                upgrade_backup.rename(canonical)
            if upgrade_backup is not None and not present(upgrade_backup):
                Path(str(upgrade_backup) + '.json').unlink(missing_ok=True)
            if backup is not None and backup.is_dir() and not present(legacy):
                backup.rename(legacy)
            raise
    print('Installed: ' + str(canonical))
    if upgrade_backup is not None:
        print('Upgrade backup outside discovery: ' + str(upgrade_backup))
    if backup is not None:
        print('Legacy backup outside skill discovery: ' + str(backup))


def next_backup(backups, name):
    index = 1
    result = backups / (name + '-' + str(index))
    while present(result) or present(Path(str(result) + '.json')):
        index += 1
        result = backups / (name + '-' + str(index))
    return result


def rollback(root, backup):
    root = root.expanduser().absolute()
    backup = backup.expanduser().absolute()
    if root.is_symlink() or backup.is_symlink() or backup.parent.is_symlink() or backup.parent != root.parent / '.prompt-forge-backups':
        raise ValueError('Rollback requires an owned backup outside this skills root')
    record_path = Path(str(backup) + '.json')
    if record_path.is_symlink():
        raise ValueError('Rollback record must not be a symlink')
    record = json.loads(record_path.read_text())
    canonical = root / 'prompt-forge'
    previous_version = recognized_version(record.get('before'))
    if record.get('root') != str(root) or previous_version is None:
        raise ValueError('Rollback backup ownership or version mismatch')
    if installed_hashes(backup) != record['before'] or installed_hashes(canonical) != record.get('after'):
        raise ValueError('Rollback refuses changed installation or backup; preserve and merge customizations')
    if present(root / 'adaptive-prompt-builder'):
        raise ValueError('Rollback refuses competing alias')
    displaced = next_backup(backup.parent, 'prompt-forge-rollback')
    canonical.rename(displaced)
    try:
        backup.rename(canonical)
    except OSError:
        displaced.rename(canonical)
        raise
    record_path.unlink()
    print('Restored v' + previous_version + ': ' + str(canonical))
    print('Displaced installation outside discovery: ' + str(displaced))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.home() / '.agents' / 'skills',
                        help='Skills discovery directory (default: ~/.agents/skills)')
    parser.add_argument('--migrate', action='store_true',
                        help='Back up a recognized unchanged legacy installation outside discovery')
    parser.add_argument('--upgrade', action='store_true',
                        help='Upgrade only exact recognized v0.2.0/v0.3.0/v0.4.0/v0.5.0, with backup')
    parser.add_argument('--rollback', type=Path, help='Restore the exact owned upgrade backup; refuses later edits')
    args = parser.parse_args()
    if args.rollback:
        if args.migrate or args.upgrade:
            parser.error('--rollback cannot be combined with --migrate or --upgrade')
        rollback(args.root, args.rollback)
    else:
        install(args.root, args.migrate, args.upgrade)


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(1)
