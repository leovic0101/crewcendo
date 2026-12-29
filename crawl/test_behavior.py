"""Offline checks for all ten roles. These test policy behavior, not LLM inference."""
from pathlib import Path
import json
import tempfile
import shutil
import unittest
from inventory import inspect_agents
from main import BRIEFS, EXPECTED, POLICY, ROOT, advance

class TeamContract(unittest.TestCase):
    def test_requirements_copy_and_profiles(self):
        self.assertEqual((ROOT/'docs/crawl.md').read_bytes(),(ROOT/'crawl/specs/001-crawl/spec.md').read_bytes())
        profile=json.loads((ROOT/'behavioral-tests/projects/shared-copilot.json').read_text())
        self.assertEqual(set(profile['rules']),{r.lower() for r in POLICY})
        self.assertEqual(set(BRIEFS),set(POLICY))
        for role in POLICY:
            guide=(ROOT/'.github/role-guides'/(role.lower()+'.md')).read_text()
            self.assertIn(BRIEFS[role],guide)
            self.assertIn(profile['rules'][role.lower()],guide)

def role_test(role):
    def test(self):
        with tempfile.TemporaryDirectory() as d:
            folder=Path(d)/'agents'
            shutil.copytree(ROOT/'agents',folder)
            inventory=inspect_agents(folder)
            self.assertTrue(inventory['ok'])
            self.assertEqual(inventory['routes'],EXPECTED)
            path=folder/(role.lower()+'.agent.md')
            raw=path.read_text()
            self.assertIn('.github/role-guides/'+role.lower()+'.md',raw)
            for claim in ('ACCEPT','APPROVE','REPAIR','VERIFY'):
                with self.assertRaises(ValueError):advance(role,claim)
            with self.assertRaises(ValueError):advance(role,'DECLINE')
            for old,new in [('send: false','send: true'),('tools: [','tools: ["undeclared", ')]:
                path.write_text(raw.replace(old,new,1))
                before=path.read_bytes()
                report=inspect_agents(folder)
                self.assertFalse(report['ok'])
                self.assertNotIn(role,report['roles'])
                self.assertEqual(before,path.read_bytes())
    return test

for role in POLICY:
    setattr(TeamContract,'test_'+role.lower()+'_authority',role_test(role))
