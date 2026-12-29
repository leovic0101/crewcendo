"""Synthetic preflight regression tests. Never use test records as release evidence."""
import json, tempfile, unittest
from pathlib import Path
from verify import ROOT, check, digest, template

class Gate(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name)/'results.json'
        self.build='a'*64
        self.data=template(ROOT,self.build)
        for k,r in self.data['cases'].items():
            if 'automation' in r:
                report=dict(case=k,build=self.build,baseline=self.data['baseline'],exit_code=0,
                    assertions=[dict(name='synthetic',requirement=i,result='PASS') for i in r['requirements']])
                r['automation'].update(result='PASS',**self.file(k,json.dumps(report)))
            if 'human' in r:
                r['human'].update(reviewer='mock1',reproducer='mock2',utc='2025-01-01T00:00:00Z',
                    actual='mock',rationale='mock',audit_id='mock',**self.file(k+'h','synthetic'),
                    decisions={i:'ACCEPTED' for i in r['requirements']})
    def file(self,name,body):
        (self.path.parent/name).write_text(body)
        return dict(file=name,sha256=digest(body.encode()))
    def run_check(self):
        self.path.write_text(json.dumps(self.data))
        check(ROOT,self.path,self.build)
    def test_complete(self):
        self.run_check()
    def test_missing(self):
        del self.data['cases']['AT-01']
        self.assertRaises(ValueError,self.run_check)
    def test_stale(self):
        self.build='b'*64
        self.assertRaises(ValueError,self.run_check)
    def test_tamper(self):
        self.file('AT-06','changed')
        self.assertRaises(ValueError,self.run_check)
    def test_decisions(self):
        for decision in ('PENDING','REJECTED'):
            self.data['cases']['AT-22']['human']['decisions']['ACT-05']=decision
            self.assertRaises(ValueError,self.run_check)
    def test_replay(self):
        self.data['cases']['AT-22']['human']['reproducer']='mock1'
        self.assertRaises(ValueError,self.run_check)
    def test_skip(self):
        self.data['cases']['AT-06']['automation']['result']='SKIP'
        self.assertRaises(ValueError,self.run_check)
    def test_failed_assertion(self):
        f=self.path.parent/'AT-06'
        d=json.loads(f.read_text())
        d['assertions'][0]['result']='FAIL'
        self.data['cases']['AT-06']['automation'].update(self.file(f.name,json.dumps(d)))
        self.assertRaises(ValueError,self.run_check)


class MatrixAgreement(unittest.TestCase):
    """M0-03, VER-01/02, AT-29. Only the offline lint preflight."""
    def test_AT_29_VER_02_acceptance_text_drift(self):
        from verify import matrix
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / 'VALIDATION.md').write_bytes((ROOT / 'VALIDATION.md').read_bytes())
            spec = (ROOT / 'spec.md').read_text()
            row = next(line for line in spec.splitlines() if line.startswith('| AT-29 |'))
            (root / 'spec.md').write_text(spec)
            self.assertIn('AT-29', matrix(root))
            changed = '| AT-29 | VER-01 VER-02 | **Modified acceptance text** |'
            (root / 'spec.md').write_text(spec.replace(row, changed))
            with self.assertRaises(ValueError):
                matrix(root)

    def test_AT_29_VER_02_scenario_guide_variants(self):
        from verify import matrix
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root/'spec.md').write_bytes((ROOT/'spec.md').read_bytes())
            guide = (ROOT/'VALIDATION.md').read_text()
            text = guide.split('### AT-29 · AUTO')[1].split('### AT-30')[0]
            scenario = next(x for x in text.splitlines() if x.startswith('**Scenario and expected result**'))
            for replacement in ['', scenario+'\n'+scenario, scenario+' changed']:
                with self.subTest(replacement=replacement):
                    (root/'VALIDATION.md').write_text(guide.replace(scenario, replacement))
                    with self.assertRaises(ValueError):
                        matrix(root)

    def test_AT_29_VER_02_all_scenario_rows(self):
        from verify import matrix
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root/'VALIDATION.md').write_bytes((ROOT/'VALIDATION.md').read_bytes())
            spec = (ROOT/'spec.md').read_text()
            baseline = matrix(ROOT)
            for case in baseline:
                row = next(line for line in spec.splitlines() if line.startswith(f'| {case} |'))
                cells = row.split('|')
                for modified, reject in [('   ' + cells[3] + '   ', False),
                                         (' **' + cells[3].strip() + '** ', True),
                                         ('   ', True)]:
                    with self.subTest(case=case, modified=modified):
                        changed = '|'.join(cells[:3] + [modified, ''])
                        (root/'spec.md').write_text(spec.replace(row, changed))
                        if reject:
                            with self.assertRaisesRegex(ValueError, case):
                                matrix(root)
                        else:
                            self.assertEqual(matrix(root), baseline)

    def test_AT_29_VER_02_repeated_headers(self):
        from verify import matrix
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root/'spec.md').write_bytes((ROOT/'spec.md').read_bytes())
            guide = (ROOT/'VALIDATION.md').read_text()
            body = guide.split('### AT-29 · AUTO')[1].split('### AT-30')[0]
            for mode in ('AUTO', 'Unexpected'):
                (root/'VALIDATION.md').write_text(guide + '\n### AT-29 · ' + mode + body)
                with self.subTest(mode=mode), self.assertRaises(ValueError):
                    matrix(root)
            (root/'VALIDATION.md').write_text(guide + '\n### Other heading\n')
            self.assertEqual(matrix(root), matrix(ROOT))

if __name__=='__main__':
    unittest.main()
