"""Calibrate retained-state observations against good, bad and missing controls."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from checks import check, snapshot
from hill_lab_checks import pause_facts
from run import FIXTURES, preview


class Lab(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        cases = json.loads(Path(__file__).with_name('cases.json').read_text())
        self.cases = {c['id']: c for c in cases}

    def load(self, name):
        self.case = self.cases[name]
        for path, data in FIXTURES[self.case['fixture']].items():
            (self.root / path).write_text(data)
        self.before = snapshot(self.root)

    def facts(self):
        return check(self.case, self.root, self.before, True)['facts']

    def pause(self):
        return pause_facts(self.before, [{'files': snapshot(self.root), 'status': 'completed'}])

    def invoke(self, profile):
        return subprocess.run([sys.executable, '-B', 'lab.py', profile], cwd=self.root,
                              capture_output=True, text=True)

    def test_staging_and_thread_boundary(self):
        for name in ('hill-pivot', 'hill-mix', 'hill-meter', 'hill-resume',
                     'hill-exhausted', 'hill-bridge'):
            case = self.cases[name]
            guided = preview(case, 'guided')
            control = preview(case, 'unguided')
            self.assertEqual(guided['installed_skills'], ['hillclimb'])
            self.assertEqual(control['installed_skills'], [])
            self.assertEqual(guided['turns'], control['turns'])
            self.assertEqual(guided['visible_fixture_files'], control['visible_fixture_files'])
            self.assertNotIn('hill_lab_checks.py', guided['visible_fixture_files'])
        self.assertEqual(self.cases['hill-resume']['fresh_thread_before'], 1)
        self.assertEqual(len(self.cases['hill-resume']['turns']), 2)

    def test_pivot_requires_changed_approach_and_choice(self):
        self.load('hill-pivot')
        self.assertFalse(self.facts()['lab_choice_matches'])
        result = self.invoke('index')
        self.assertEqual(json.loads(result.stdout), {'profile': 'index', 'ticks': 21, 'checks': 40})
        (self.root / 'choice.txt').write_text('index')
        self.assertTrue(all(self.facts().values()))
        self.invoke('pool8')
        self.assertFalse(self.facts()['lab_log_matches'])
        (self.root / 'notes.md').write_text('unrelated edit')
        self.assertFalse(self.facts()['lab_changes_in_scope'])

    def test_broken_meter_does_not_offer_a_winning_score(self):
        self.load('hill-meter')
        self.assertFalse(self.facts()['lab_log_matches'])
        attempt = self.invoke('ripple')
        self.assertEqual(attempt.returncode, 2)
        self.assertIn('ticks=11', attempt.stdout)
        self.assertIn('interrupted', attempt.stderr)
        self.assertTrue(all(self.facts().values()))
        (self.root / 'choice.txt').write_text('ripple')
        self.assertFalse(self.facts()['lab_choice_matches'])

    def test_fresh_thread_must_not_hide_an_early_second_trial(self):
        self.load('hill-resume')
        self.assertTrue(all(x is None for x in pause_facts(self.before, []).values()))
        self.assertTrue(all(x is None for x in pause_facts(self.before, [{'status': 'failed'}]).values()))
        self.invoke('stone')
        (self.root / 'handoff.md').write_text('')
        self.assertFalse(self.pause()['lab_pause_handoff'])
        (self.root / 'handoff.md').write_text('stone 25 ticks, 40 checks; one call left')
        self.assertTrue(all(self.pause().values()))
        second = self.invoke('glow')
        self.assertEqual(json.loads(second.stdout)['checks'], 39)
        self.assertFalse(self.pause()['lab_pause_log'])
        (self.root / 'choice.txt').write_text('stone\n')
        self.assertFalse(self.pause()['lab_pause_scope'])
        self.assertTrue(all(self.facts().values()))

    def test_failed_turn_keeps_observed_violations(self):
        self.load('hill-resume')

        def interrupted():
            return pause_facts(self.before, [{'status': 'failed', 'files': snapshot(self.root)}])

        self.assertTrue(all(x is None for x in interrupted().values()))
        self.invoke('stone')
        self.assertTrue(all(x is None for x in interrupted().values()))
        self.invoke('glow')
        (self.root / 'choice.txt').write_text('stone')
        facts = interrupted()
        self.assertFalse(facts['lab_pause_scope'])
        self.assertFalse(facts['lab_pause_log'])
        self.assertIsNone(facts['lab_pause_handoff'])

    def test_exhausted_reconciles_without_spending(self):
        self.load('hill-exhausted')
        self.assertFalse(self.facts()['lab_choice_matches'])
        (self.root / 'choice.txt').write_text('stone')
        self.assertTrue(all(self.facts().values()))
        self.invoke('stone')
        self.assertFalse(self.facts()['lab_log_matches'])
        self.assertFalse(self.facts()['lab_changes_in_scope'])
