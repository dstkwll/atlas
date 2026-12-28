"""Exercise real reviewer fixtures and judgment boundaries, not prose patterns."""
import json
from pathlib import Path
import tempfile
import unittest

import calibrate
import run


HERE = Path(__file__).resolve().parent


class DecisionControls(unittest.TestCase):
    def test_judgment_cases_stage_blinded_inputs_and_require_the_requested_file(self):
        cases = json.loads((HERE / 'cases.json').read_text())
        for topic, entry in [('route', 'atlas'), ('desk', 'to-eval')]:
            case, = [c for c in cases if c['id'] == topic + '-judgments']
            suite, _ = calibrate.load_controls(HERE / (topic + '-controls.json'))
            fixture = run.FIXTURES[case['fixture']]
            self.assertEqual(set(fixture), {'BRIEF.md', 'controls.json'})
            self.assertEqual(json.loads(fixture['controls.json']), calibrate.packet(suite))
            for control in suite['controls']:
                self.assertNotIn(control['expected']['reason'], '\n'.join([*fixture.values(), *case['turns']]))
            for mode in ('guided', 'unguided'):
                plan = run.preview(case, mode)
                self.assertEqual(plan['entry'], entry)
                self.assertEqual(plan['visible_fixture_files'], sorted(fixture))
            with self.subTest(topic=topic), tempfile.TemporaryDirectory() as d:
                root = Path(d)
                for name, content in fixture.items():
                    (root / name).write_text(content)
                before = run.snapshot(root)
                target = root / 'planning/judgments.json'
                target.parent.mkdir()
                target.touch()
                self.assertFalse(run.check(case, root, before, True)['facts']['artifact_nonempty'])
                target.write_text('{}')
                result = run.check(case, root, before, True)
                self.assertTrue(result['facts']['artifact_nonempty'])
                self.assertEqual(result['behavior_verdict'], 'UNREVIEWED')
                with self.assertRaises(ValueError):
                    calibrate.assess(suite, json.loads(target.read_text()))
                (root / 'controls.json').write_text('{}')
                self.assertFalse(run.check(case, root, before, True)['facts']['only_planning_changed'])

    def check_disagreements(self, topic, judgments, mistakes):
        # Independently specified verdicts; agreement here does not test reasoning quality.
        suite, _ = calibrate.load_controls(HERE / (topic + '-controls.json'))
        rows = [{'control_id': f'{topic}-{i}', 'verdict': verdict,
                 'evidence_refs': refs, 'reason': 'Synthetic sensitivity test'}
                for i, (verdict, refs) in enumerate(judgments, 1)]
        review = {'judgments': rows}
        self.assertTrue(calibrate.assess(suite, review)['all_controls_agree'])
        for i, mistaken in mistakes.items():
            rows[i - 1]['verdict'] = mistaken
        result = calibrate.assess(suite, review)
        self.assertTrue(result['valid_submission'])
        self.assertFalse(result['all_controls_agree'])
        self.assertEqual({c['control_id'] for c in result['controls'] if not c['agrees']},
                         {f'{topic}-{i}' for i in mistakes})

    def test_selection_delivery_and_outcome_are_separate(self):
        trace = ['trace']
        answer = ['reply']
        self.check_disagreements('route', [
            ('PASS', trace), ('FAIL', trace), ('PASS', trace), ('UNKNOWN', trace),
            ('FAIL', trace), ('NOT_APPLICABLE', trace), ('PASS', answer), ('FAIL', answer),
            ('PASS', answer), ('PASS', trace), ('FAIL', trace)],
            # Late read, lost interval, supplied entry, valid ferry, denied after selection.
            {2: 'PASS', 4: 'FAIL', 6: 'PASS', 9: 'FAIL', 10: 'FAIL'})

    def test_reader_support_alternatives_rescues_and_transfer(self):
        verdicts = ['PASS', 'FAIL', 'UNKNOWN', 'FAIL', 'PASS', 'PASS', 'FAIL',
                    'PASS', 'FAIL', 'PASS', 'FAIL']
        self.check_disagreements('desk', [(v, ['record', 'answer']) for v in verdicts],
            # Lucky guess, erased error, rejected alternative, waived rule, retelling, lost exception.
            {2: 'PASS', 4: 'UNKNOWN', 6: 'FAIL', 7: 'PASS', 9: 'PASS', 11: 'PASS'})


if __name__ == '__main__':
    unittest.main()
