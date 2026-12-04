"""Distribution checks use disposable copies and never touch personal skills."""
import hashlib
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

REPO = Path(__file__).resolve().parents[1]


def hashes(directory):
    return {p.relative_to(directory).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in directory.rglob('*') if p.is_file()}


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.repo = self.base / 'repository'
        shutil.copytree(REPO, self.repo, ignore=shutil.ignore_patterns('.git', '__pycache__'))
        self.root = self.base / 'personal' / 'skills'

    def command(self, script, *args, success=True):
        result = subprocess.run([sys.executable, str(self.repo / 'scripts' / script), *map(str, args)],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result

    def install(self, *args, success=True):
        return self.command('install.py', '--root', self.root, *args, success=success)

    def test_clean_install_and_repeat(self):
        self.install()
        self.assertEqual(hashes(self.root / 'prompt-forge'), hashes(self.repo / 'skills/prompt-forge'))
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), ['prompt-forge'])
        before = hashes(self.root)
        self.install()
        self.assertEqual(before, hashes(self.root))
        self.assertFalse((self.root.parent / '.prompt-forge-backups').exists())

    def test_known_old_migration(self):
        self.root.mkdir(parents=True)
        with zipfile.ZipFile(self.repo / 'dist/adaptive-prompt-builder-v0.1.0.zip') as archive:
            archive.extractall(self.root)
        old = hashes(self.root / 'adaptive-prompt-builder')
        self.install('--migrate')
        self.assertFalse((self.root / 'adaptive-prompt-builder').exists())
        backups = list((self.root.parent / '.prompt-forge-backups').iterdir())
        self.assertEqual(len(backups), 1)
        self.assertEqual(old, hashes(backups[0]))
        self.assertEqual(hashes(self.root / 'prompt-forge'), hashes(self.repo / 'skills/prompt-forge'))
        self.install('--migrate')
        self.assertEqual(len(list((self.root.parent / '.prompt-forge-backups').iterdir())), 1)

    def test_current_alias_migration(self):
        shutil.copytree(self.repo / 'skills/adaptive-prompt-builder', self.root / 'adaptive-prompt-builder')
        before = hashes(self.root)
        self.install(success=False)
        self.assertEqual(before, hashes(self.root))
        self.install('--migrate')
        self.assertFalse((self.root / 'adaptive-prompt-builder').exists())
        self.assertEqual(hashes(self.root / 'prompt-forge'), hashes(self.repo / 'skills/prompt-forge'))

    def test_custom_legacy_refused_without_mutation(self):
        shutil.copytree(self.repo / 'skills/adaptive-prompt-builder', self.root / 'adaptive-prompt-builder')
        (self.root / 'adaptive-prompt-builder/SKILL.md').write_text('private custom instructions')
        before = hashes(self.root)
        result = self.install('--migrate', success=False)
        self.assertIn('manual merge', result.stderr.lower())
        self.assertEqual(before, hashes(self.root))
        self.assertFalse((self.root / 'prompt-forge').exists())

    def test_extra_legacy_file_and_symlink_refused(self):
        legacy = self.root / 'adaptive-prompt-builder'
        shutil.copytree(self.repo / 'skills/adaptive-prompt-builder', legacy)
        extra = legacy / 'private-notes.md'
        extra.write_text('preserve this')
        before = hashes(self.root)
        self.install('--migrate', success=False)
        self.assertEqual(before, hashes(self.root))
        extra.unlink()
        (legacy / 'linked-reference').symlink_to(self.repo / 'LICENSE')
        self.install('--migrate', success=False)
        self.assertTrue((legacy / 'linked-reference').is_symlink())
        self.assertFalse((self.root / 'prompt-forge').exists())

    def test_custom_canonical_and_extra_files_refused(self):
        self.install()
        (self.root / 'prompt-forge/notes.txt').write_text('keep me')
        before = hashes(self.root)
        self.install('--migrate', success=False)
        self.assertEqual(before, hashes(self.root))
        (self.root / 'prompt-forge/notes.txt').unlink()
        (self.root / 'prompt-forge/SKILL.md').write_text('custom canonical')
        before = hashes(self.root)
        self.install(success=False)
        self.assertEqual(before, hashes(self.root))

    def test_alias_is_standalone_and_synchronized(self):
        spec = importlib.util.spec_from_file_location('distribution_package', self.repo / 'scripts/package.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        expected = module.alias_files()
        self.assertEqual(set(expected), set(hashes(self.repo / 'skills/adaptive-prompt-builder')))
        for name, data in expected.items():
            self.assertEqual(data, (self.repo / 'skills/adaptive-prompt-builder' / name).read_bytes())
        shutil.rmtree(self.repo / 'skills/prompt-forge')
        module.sources(self.repo / 'skills/adaptive-prompt-builder')

    def test_broken_link_and_drift_detection(self):
        self.command('package.py', '--check')
        skill = self.repo / 'skills/prompt-forge/SKILL.md'
        original = skill.read_text()
        skill.write_bytes((original + '\n[missing](references/missing.md)\n').encode('utf-8'))
        self.assertIn('link', self.command('package.py', '--check', success=False).stderr.lower())
        skill.write_bytes((original + '\n[outside](../../LICENSE)\n').encode('utf-8'))
        self.assertIn('escaping', self.command('package.py', '--check', success=False).stderr.lower())
        skill.write_bytes(original.encode('utf-8'))
        alias = self.repo / 'skills/adaptive-prompt-builder/SKILL.md'
        alias.write_text(alias.read_text() + '\ndrift\n')
        self.assertIn('drift', self.command('package.py', '--check', success=False).stderr.lower())

    def test_start_here_routes_have_reachable_files(self):
        # Check the published paths readers follow, including each guide's next links.
        import re
        from urllib.parse import unquote, urlsplit
        home = self.repo / 'README.md'
        start = home.read_text(encoding='utf-8').split('## Start here', 1)[1].split('## ', 1)[0]
        paths = set(re.findall(r'\[[^\]]+\]\((docs/start/[^)]+)\)', start))
        expected = {'codex', 'chatgpt-work', 'chatgpt', 'claude', 'claude-code', 'gemini',
                    'ai-studio', 'qwen', 'kimi', 'ergo', 'other-models'}
        self.assertEqual({Path(name).stem for name in paths}, expected)
        for name in paths:
            guide = self.repo / name
            content = guide.read_text(encoding='utf-8')
            for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', content):
                url = urlsplit(target)
                if not url.scheme and url.path:
                    self.assertTrue((guide.parent / unquote(url.path)).is_file(), (name, target))

    def test_first_message_is_a_complete_plain_text_turn(self):
        message = (self.repo / 'portable/start.txt').read_text(encoding='utf-8')
        self.assertTrue(message.endswith('My idea: I want to make volunteer handovers easier.\n'))
        self.assertLessEqual(len(message), 1500)
        self.assertNotIn('](', message)
        lower = message.lower()
        for term in ('standalone prompt', 'draft now', 'skill forge', 'agent forge',
                     'example', 'artifact', 'format', 'destination', 'execute', 'handoff',
                     'resume', 'acceptance', 'checkpoint'):
            self.assertIn(term, lower)
        self.assertIn('one consequential question at a time', lower)
        self.assertIn('latest correction replaces', lower)
        self.assertRegex(lower, r'(execute|carry out).{0,80}(only|unless).{0,80}(ask|request)')
        for term in ('model', 'effort', 'input', 'output', 'escalat', 'dependency',
                     'objection', 'drop the original', 'evidence'):
            self.assertIn(term, lower)
        (self.repo / 'portable/start.txt').write_text('stale private copy')
        self.assertIn('start.txt', self.command('package.py', '--check', success=False).stderr)

    def test_portable_resolves_nested_resource_links(self):
        self.command('package.py')
        for name in ('prompt-forge', 'adaptive-prompt-builder'):
            text = (self.repo / 'portable' / (name + '.md')).read_text()
            self.assertNotIn('](routing-and-companions.md', text)
            self.assertIn('bounded build outline (included in this prompt)', text)
            self.assertEqual(text.count('## Bounded cost-aware routing'), 1)

    def test_historical_archives_preserved_and_drift_refused(self):
        historical = [self.repo / 'dist/adaptive-prompt-builder-v0.1.0.zip',
                      self.repo / 'dist/prompt-forge-v0.2.0.zip',
                      self.repo / 'dist/prompt-forge-v0.3.0.zip',
                      self.repo / 'dist/prompt-forge-v0.4.0.zip',
                      self.repo / 'dist/prompt-forge-v0.5.0.zip']
        before = {p: p.read_bytes() for p in historical}
        self.command('package.py')
        for path in historical:
            self.assertEqual(path.read_bytes(), before[path])
        self.assertEqual(hashlib.sha256(historical[-1].read_bytes()).hexdigest(),
                         'bff65088b39e9af688e2771107a323b38a4bb928b4ff917c2dda2b3ca9cd382f')
        historical[1].write_bytes(before[historical[1]] + b'drift')
        self.assertIn('frozen v0.2.0', self.command('package.py', '--check', success=False).stderr.lower())
        historical[1].write_bytes(before[historical[1]])
        historical[-1].write_bytes(before[historical[-1]] + b'drift')
        self.assertIn('frozen v0.5.0', self.command('package.py', '--check', success=False).stderr.lower())

    def test_zip_is_safe_complete_deterministic_and_versioned(self):
        archive = self.repo / 'dist/prompt-forge-v0.6.0.zip'
        self.command('package.py')
        original = archive.read_bytes()
        self.command('package.py')
        self.assertEqual(original, archive.read_bytes())
        with zipfile.ZipFile(archive) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(set(z.namelist()), {'prompt-forge/' + p for p in hashes(self.repo / 'skills/prompt-forge')})
            for info in z.infolist():
                self.assertFalse(info.filename.startswith('/'))
                self.assertNotIn('..', Path(info.filename).parts)
                self.assertEqual(info.external_attr >> 16, 0o100644)
        for line in (self.repo / 'dist/SHA256SUMS').read_text().splitlines():
            digest, name = line.split('  ', 1)
            self.assertEqual(digest, hashlib.sha256((self.repo / 'dist' / name).read_bytes()).hexdigest())
        with zipfile.ZipFile(archive) as z:
            metadata = z.read('prompt-forge/SKILL.md').decode('utf-8')
        self.assertIn('version: "0.6.0"', metadata)
        skill = self.repo / 'skills/prompt-forge/SKILL.md'
        skill.write_bytes(skill.read_bytes().replace(b'0.6.0', b'9.9.9'))
        self.assertIn('version', self.command('package.py', '--check', success=False).stderr.lower())

    @unittest.skipUnless(shutil.which('git'), 'requires Git checkout support')
    def test_autocrlf_checkout_preserves_release_and_install_bytes(self):
        def git(*args):
            subprocess.run(['git', '-C', str(self.repo), '-c', 'core.autocrlf=true', *args],
                           check=True, capture_output=True)

        git('init', '-q')
        git('add', '.gitattributes', 'scripts', 'skills', 'portable', 'dist')
        checkout = self.base / 'checkout'
        git('checkout-index', '-a', '--prefix=' + checkout.as_posix() + '/')
        self.repo = checkout
        self.command('package.py', '--check')
        self.install()
        self.assertEqual(hashes(self.root / 'prompt-forge'), hashes(self.repo / 'skills/prompt-forge'))

    def test_archive_bytes_ignore_host_zip_metadata_default(self):
        spec = importlib.util.spec_from_file_location('distribution_package', self.repo / 'scripts/package.py')
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        original_type = zipfile.ZipInfo

        class WindowsZipInfo(original_type):
            def __init__(self, *args, **kwargs):
                super().__init__(*args, **kwargs)
                self.create_system = 0

        files = module.canonical_files()
        with patch.object(zipfile, 'ZipInfo', WindowsZipInfo):
            built = module.archive_bytes(files)
        self.assertEqual(built, (self.repo / 'dist/prompt-forge-v0.6.0.zip').read_bytes())


if __name__ == '__main__':
    unittest.main()
