"""Isolated checks of the Crawl inventory contract."""
import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path

from inventory import inspect_agents


def sample(role, target):
    names = ['read','search','edit','execute']
    count = 2 if role in ('Sentinel','Bastion','Scout','Lens') else 3 if role in ('Compass','Atlas','Scribe') else 4
    return f'''---
name: {role}
description: "A fixture."
tools: {json.dumps(names[:count])}
handoffs:
  - label: Continue with {target}
    agent: {target}
    prompt: Review the current task under the active repository instructions and report blockers.
    send: false
---

Read the local role guide. Only examine synthetic fixtures.
'''


class InventoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / 'agents'
        self.root.mkdir()
        names = ['Compass','Atlas','Forge','Probe','Sentinel','Anchor','Scribe','Bastion','Scout','Lens']
        for role, target in zip(names, names[1:]+names[:1]):
            (self.root / (role.lower()+'.agent.md')).write_text(sample(role,target))
        self.subject = self.root / 'sentinel.agent.md'
        self.original = self.subject.read_text()

    def blocked(self):
        result = inspect_agents(self.root)
        self.assertFalse(result['ok'])
        self.assertTrue(result['errors'])
        self.assertNotIn('SECRET',json.dumps(result))

    def test_valid_sorted_hashed_and_unchanged(self):
        before = {p:p.read_bytes() for p in self.root.iterdir()}
        result = inspect_agents(self.root)
        self.assertTrue(result['ok'],result['errors'])
        self.assertEqual(len(result['routes']),10)
        self.assertEqual(result['routes'],sorted(result['routes']))
        self.assertIn(['Sentinel','Anchor'],result['routes'])
        self.assertEqual(result['roles']['Sentinel']['tools'],['read','search'])
        self.assertEqual(result['roles']['Sentinel']['sha256'],hashlib.sha256(before[self.subject]).hexdigest())
        self.assertEqual(before,{p:p.read_bytes() for p in self.root.iterdir()})

    def test_rejects_unsafe_or_ambiguous_metadata(self):
        for old,new in [('send: false','send: true'), ('send: false','send: false\n    send: true'),
                        ('name: Sentinel','name: Forge'),('name: Sentinel','name: Sentinel\nhooks: SECRET'),
                        ('"search"','"search","execute"'),('agent: Anchor','agent: SECRET'),
                        ('    send: false\n',''), ('prompt: Review','prompt: SECRET'),
                        ('"A fixture."','""')]:
            with self.subTest(change=new):
                self.subject.write_text(self.original.replace(old,new))
                self.blocked()

    def test_duplicate_and_self_handoffs(self):
        block = self.original.split('handoffs:\n')[1].split('---')[0]
        self.subject.write_text(self.original.replace(block,block*2))
        self.blocked()
        self.subject.write_text(sample('Sentinel','Sentinel'))
        self.blocked()

    def test_invalid_bytes_size_and_empty_body(self):
        for raw in (b'\xff',self.original.encode()+b'x'*65536,self.original.split('Read the local')[0].encode()):
            self.subject.write_bytes(raw)
            self.blocked()

    def test_unexpected_file_and_missing_role(self):
        extra = self.root/'SECRET.agent.md'
        extra.write_text(self.original)
        self.blocked()
        extra.unlink()
        self.subject.unlink()
        self.blocked()

    def test_no_symlinks_or_special_files(self):
        outside = self.root.parent/'SECRET'
        self.subject.rename(outside)
        self.subject.symlink_to(outside)
        self.blocked()
        self.subject.unlink()
        os.mkfifo(self.subject)
        self.blocked()
        self.subject.unlink()
        outside.rename(self.subject)
        link = self.root.parent/'link'
        link.symlink_to(self.root)
        self.assertFalse(inspect_agents(link)['ok'])

    def test_nonexistent_directory(self):
        self.assertFalse(inspect_agents(self.root/'SECRET')['ok'])


if __name__ == '__main__':
    unittest.main()
