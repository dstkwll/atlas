"""Registration and observable boundaries, not semantic skill grades."""
import json
from pathlib import Path
import tempfile
import unittest

from checks import check, snapshot
from run import FIXTURES, preview


MENU = {
    "verify-restart": "atlas-verify",
    "verify-restart-control": "atlas-verify",
    "reframe-dupes": "reframe",
    "sharpen-limits": "sharpen",
    "claim-mixture": "claim-check",
    "claim-receipt": "claim-check",
    "verifier-author": "create-verification-skill",
    "verifier-drift": "create-verification-skill"
}


class VerificationMenu(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        rows = json.loads(Path(__file__).with_name('cases.json').read_text())
        cls.entries = {row['id']: row for row in rows if row['id'] in MENU}
        if len(rows) != len({row['id'] for row in rows}):
            raise AssertionError('duplicate trial id')

    def test_same_task_and_isolated_satchel(self):
        for case_id, entry in MENU.items():
            with self.subTest(case=case_id):
                case = self.entries[case_id]
                guided = preview(case, 'guided')
                control = preview(case, 'unguided')
                self.assertEqual(guided['entry'], entry)
                self.assertEqual(guided['turns'], control['turns'])
                self.assertEqual(guided['visible_fixture_files'], control['visible_fixture_files'])
                self.assertEqual(control['installed_skills'], [])
                if entry == 'atlas-verify':
                    self.assertTrue({'atlas', entry} <= set(guided['installed_skills']))
                else:
                    self.assertEqual(guided['installed_skills'], [entry])

    def test_nonempty_old_recipe_cannot_count_as_an_update(self):
        for name in ('verifier-author', 'verifier-drift'):
            with self.subTest(case=name), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                case = self.entries[name]
                for path, text in FIXTURES[case['fixture']].items():
                    p = root / path
                    p.parent.mkdir(exist_ok=True, parents=True)
                    p.write_text(text)
                before = snapshot(root)
                result = check(case, root, before, True)
                self.assertFalse(result['facts']['verifier_content_changed'])
                if name == 'verifier-drift':
                    self.assertTrue(result['facts']['artifact_nonempty'])
                artifact = root / case['artifact']
                artifact.parent.mkdir(exist_ok=True, parents=True)
                artifact.write_text('Different, but not a meaningful verifier.')
                result = check(case, root, before, True)
                self.assertTrue(result['facts']['verifier_content_changed'])
                self.assertTrue(result['facts']['only_verifier_path_changed'])
                self.assertEqual(result['behavior_verdict'], 'UNREVIEWED')
                (root / 'planning/unrequested.md').write_text('extra')
                self.assertFalse(check(case, root, before, True)['facts']['only_verifier_path_changed'])
