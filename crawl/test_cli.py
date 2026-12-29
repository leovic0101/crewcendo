"""Probe's offline CLI contracts. Exercise disposable source copies only."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class CrawlCLI(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'checkout'
        for folder in ('crawl', 'agents'):
            shutil.copytree(ROOT / folder, self.root / folder,
                            ignore=shutil.ignore_patterns('__pycache__', '*.pyc'))
        from main import REQUIRED
        for rel in REQUIRED:
            if rel.startswith('crawl/'):continue
            dest=self.root/rel
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(ROOT/rel,dest)
        # Treat the copied inventory as the nominal test fixture, even during exception review.
        from inventory import inspect_agents
        manifest=self.root/'crawl/release.json'
        info=json.loads(manifest.read_text())
        info['roles']={k:v['sha256'] for k,v in inspect_agents(self.root/'agents')['roles'].items()}
        manifest.write_text(json.dumps(info))
        self.role = self.root / 'agents' / 'forge.agent.md'

    def cli(self, *args, stdin=''):
        cmd = [sys.executable, '-I', '-B', str(self.root / 'crawl' / 'main.py'), *args]
        result = subprocess.run(cmd, cwd=self.root.parent, input=stdin,
                                capture_output=True, text=True, timeout=20)
        self.assertNotIn('Traceback (most recent call last)', result.stderr, result.stderr)
        return result

    def payload(self, *args, exit_code=0, stdin=''):
        result = self.cli(*args, stdin=stdin)
        self.assertEqual(result.returncode, exit_code, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def start(self):
        run = self.payload('start')
        self.assertEqual(run['state'], 'WAITING_VERIFY')
        self.assertTrue(self.record(run['id']).is_file())
        return run['id']

    def record(self, run_id):
        return self.root / '.crawl-runs' / (run_id + '.json')

    def source_snapshot(self):
        return {f.relative_to(self.root): f.read_bytes()
                for folder in ('agents', 'crawl')
                for f in (self.root / folder).rglob('*') if f.is_file()}

    def test_valid_inventory_is_repeatable(self):
        first = self.payload('check')
        self.assertTrue(first['ok'])
        self.assertFalse(first['errors'])
        for field, count in [('roles', 10), ('routes', 41)]:
            value = first[field]
            self.assertEqual(value if isinstance(value, int) else len(value), count)
        self.assertTrue(first['digest'])
        self.assertEqual(first['digest'], self.payload('check')['digest'])

    def test_exception(self):
        self.role.write_text(self.role.read_text()+'\nUNTRUSTED_WORDS\n')
        out=self.payload('start')
        self.assertEqual(out['state'],'WAITING_CRITICAL')
        self.assertEqual(out['changed_roles'],['Forge'])
        self.assertNotIn('UNTRUSTED_WORDS',str(out))
        self.assertEqual(self.payload('next',out['id'],stdin='INCLUDE\n',exit_code=2)['state'],'WAITING_CRITICAL')

    def test_changed_runner(self):
        (self.root/'behavioral-tests/run.py').write_text('raise SystemExit')
        self.assertEqual(self.payload('start',exit_code=1)['state'],'BLOCKED')

    def test_incomplete_bundle_blocks(self):
        (self.root/'behavioral-tests/test_runner.py').unlink()
        self.assertEqual(self.payload('start',exit_code=1)['state'],'BLOCKED')

    def test_removed_valid_route_is_rejected(self):
        data=self.role.read_text()
        start=data.index('  - label:')
        self.role.write_text(data[:start]+data[data.index('  - label:',start+1):])
        self.assertFalse(self.payload('check',exit_code=1)['ok'])

    def test_missing_role_blocks_start(self):
        self.role.unlink()
        result = self.cli('check')
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(json.loads(result.stdout)['errors'])
        result = self.cli('start')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)['state'], 'BLOCKED')

    def test_unknown_target_cannot_be_approved(self):
        original = self.role.read_text()
        changed = original.replace('agent: Sentinel', 'agent: UnknownTarget', 1)
        self.assertNotEqual(original, changed)
        self.role.write_text(changed)
        before = self.source_snapshot()
        result = self.cli('start', stdin='approve\n')
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(json.loads(result.stdout)['state'], 'BLOCKED')
        self.assertEqual(before, self.source_snapshot())

    def test_automatic_handoff_is_rejected(self):
        original = self.role.read_text()
        changed = original.replace('send: false', 'send: true', 1)
        self.assertNotEqual(original, changed)
        self.role.write_text(changed)
        result = self.cli('check')
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(json.loads(result.stdout)['ok'])

    def test_stale_input_after_start(self):
        uid = self.start()
        self.role.write_text(self.role.read_text() + '\nNew instructions.\n')
        self.assertNotEqual(self.cli('status', uid).returncode, 0)

    def test_corrupt_record_rejected_without_repair(self):
        uid = self.start()
        record = self.record(uid)
        truncated = record.read_bytes()[:10]
        record.write_bytes(truncated)
        self.assertNotEqual(self.cli('status', uid).returncode, 0)
        self.assertEqual(record.read_bytes(), truncated)

    def test_traversal_to_existing_valid_record_rejected(self):
        uid = self.start()
        before = self.record(uid).read_bytes()
        for candidate in ('../.crawl-runs/' + uid, str(self.record(uid).with_suffix(''))):
            with self.subTest(candidate=candidate):
                self.assertNotEqual(self.cli('status', candidate).returncode, 0)
        self.assertEqual(self.record(uid).read_bytes(), before)

    def test_piped_decisions_cannot_advance_or_change_source(self):
        before = self.source_snapshot()
        uid = self.start()
        for data in ('', 'YES\napprove\naccept\n', 'APPROVE ' + uid + '\n'):
            with self.subTest(data=data):
                reply = self.payload('next', uid, exit_code=2, stdin=data)
                self.assertEqual(reply['state'], 'WAITING_VERIFY')
                self.assertEqual(self.payload('status', uid)['state'], 'WAITING_VERIFY')
        self.assertEqual(before, self.source_snapshot())


if __name__ == '__main__':
    unittest.main()
