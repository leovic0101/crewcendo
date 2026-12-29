"""Independent synthetic workflow tests. No production approval or Copilot calls."""
import io
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from concurrent.futures import ThreadPoolExecutor
from contextlib import redirect_stderr
import main as app

class Gates(unittest.TestCase):
    def setUp(self):
        self.original_snapshot=app.snapshot
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        for attr,value in [('STORE',Path(tmp.name)/'journal'),('snapshot',lambda:self.inv)]:
            override=patch.object(app,attr,value)
            override.start()
            self.addCleanup(override.stop)
        self.inv={'ok':True,'digest':'f'*64,'errors':[]}
        self.rec=app.new_record(self.inv)
        with app.lock(): app.store(self.rec)
        self.cur=app.view(self.rec,self.inv)

    def step(self,action):
        return app.commit(self.cur['id'],self.cur['request'],action,'synthetic observation')

    def test_full_order_and_no_skipping(self):
        for state in app.STEPS[:-1]:
            self.assertEqual(self.cur['state'],state)
            if state!='WAITING_ACCEPTANCE':
                with self.assertRaises(ValueError): self.step('ACCEPT')
            action='RECORD' if state in app.POLICY else {'WAITING_VERIFY':'VERIFY','WAITING_ACCEPTANCE':'ACCEPT'}.get(state,'APPROVE')
            self.cur=self.step(action)
        self.assertEqual(self.cur['state'],'ACCEPTED_LOCAL')
        self.assertEqual(sum(x['action']=='ACCEPT' for x in self.cur['events']),1)
        with self.assertRaises(ValueError):self.step('ACCEPT')

    def test_replay_and_concurrency(self):
        def worker(i):
            try:return self.step('VERIFY')['state']
            except ValueError:return 'denied'
        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertCountEqual(pool.map(worker,[1,2]),['WAITING_ACCEPTANCE','denied'])

    def test_decline_final(self):
        self.cur=self.step('VERIFY')
        self.cur=self.step('DECLINE')
        self.assertEqual(self.cur['state'],'REJECTED')
        with self.assertRaises(ValueError):self.step('VERIFY')

    def test_blocked_only_repair_or_decline(self):
        for action in ('APPROVE','RECORD','VERIFY','ACCEPT'):
            with self.assertRaises(ValueError):app.advance('BLOCKED',action)
        for action in ('INCLUDE','DECLINE','REPAIR'):
            with self.assertRaises(ValueError):app.advance('BLOCKED',action)

    def test_critical(self):
        self.inv['critical']=['Forge']
        self.assertEqual(app.view(self.rec,self.inv)['state'],'WAITING_CRITICAL')
        for action in ('ACCEPT','VERIFY'):
            with self.assertRaises(ValueError):app.advance('WAITING_CRITICAL',action)
        self.assertEqual(app.advance('WAITING_CRITICAL','INCLUDE'),'WAITING_VERIFY')
        self.assertEqual(app.advance('WAITING_CRITICAL','DECLINE'),'REJECTED')

    def test_modified_record(self):
        out=self.step('VERIFY')
        rec=app.read(out['id'])
        rec['events'][0]['evidence']='altered'
        with self.assertRaises(ValueError):app.replay(rec,self.inv)

    def test_stale_prompt(self):
        self.inv=dict(self.inv,digest='b'*64)
        with self.assertRaises(ValueError):self.step('VERIFY')

    def test_expiry_and_wrong_challenge(self):
        self.cur=self.step("VERIFY")
        with redirect_stderr(io.StringIO()),patch.object(app.sys.stdin,'isatty',return_value=True),patch.object(app.sys.stdout,'isatty',return_value=True),patch.object(app.sys.stderr,'isatty',return_value=True),patch('builtins.input',side_effect=['invalid','ACCEPT']),patch.object(app.secrets,'token_hex',return_value='1234'),patch.object(app.time,'monotonic',side_effect=[0,1,302]):
            for i in range(2):
                with self.assertRaises(ValueError):app.decide(self.cur)
        self.assertEqual(len(app.read(self.cur['id'])['events']),1)

    def test_ten_roles_never_approve_in_notes(self):
        for role in app.POLICY:
            with self.assertRaises(ValueError):app.advance(role,'APPROVE')
            with self.assertRaises(ValueError):app.advance(role,'RECORD')

    def test_stale_loaded_brief(self):
        with patch.object(app,'BRIEF_BYTES',b'different'):
            with self.assertRaises(ValueError):self.original_snapshot()

    def test_failed_verification_blocks(self):
        from subprocess import CompletedProcess
        with patch.object(app.subprocess,'run',return_value=CompletedProcess([],1,b'',b'FAILED')):
            with self.assertRaises(ValueError):app.verify(dict(self.cur,state='WAITING_VERIFY'))
        self.assertFalse(app.read(self.cur['id'])['events'])
