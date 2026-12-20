import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from evaluation import human_review as hr


class HumanReviewTests(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        patch = mock.patch.object(hr, 'OUT', Path(self.folder.name))
        patch.start()
        self.addCleanup(patch.stop)

    def run_with(self, replies, step=hr.review):
        out = io.StringIO()
        with mock.patch('builtins.input', side_effect=replies), contextlib.redirect_stdout(out):
            step()
        return out.getvalue()

    def test_sample_is_fixed_and_complete(self):
        items, marks = hr.build_sample()
        self.assertEqual(items, hr.build_sample()[0])
        self.assertEqual(len(items), 75)
        self.assertEqual(len({i['item_id'] for i in items}), 75)
        self.assertEqual(sum(i['item_id'].startswith('random') for i in items), 45)
        for values in marks.values():
            self.assertTrue(set(values.values()) <= {'Success', 'Failure', 'Unclear', 'Yes', 'No'})

    def test_screen_hides_model_and_ai_mark(self):
        text = self.run_with(['Test Person', 'n', 'q']).lower()
        for word in ('qwen', 'gemma', 'llama', 'codex', 'protected v2', 'baseline', 'provisional'):
            self.assertNotIn(word, text)

    def test_full_review_then_report(self):
        items, marks = hr.build_sample()
        letters = {'Success': 's', 'Failure': 'f', 'Unclear': 'u', 'Yes': 'y', 'No': 'n'}
        replies = ['Test Person', 'n'] + [letters[v] for i in items for v in marks[i['item_id']].values()]
        self.run_with(replies)
        text = self.run_with([], hr.report)
        self.assertIn('Differences (0)', text)
        self.assertIn('not a team review', text)

    def test_back_and_quit_keep_the_place(self):
        items, marks = hr.build_sample()
        first = ['u'] * len(marks[items[0]['item_id']])
        self.run_with(['Test Person', 'n', *first, 'b', 'q'])
        state = json.loads((hr.OUT / 'review.json').read_text(encoding='utf-8'))
        self.assertEqual(state['judgments'], {})

    def test_report_needs_every_judgment(self):
        self.assertIn('75 answers still need', self.run_with([], hr.report))

    def test_second_look_keeps_the_first_judgments(self):
        items, marks = hr.build_sample()
        letters = {'Success': 's', 'Failure': 'f', 'Unclear': 'u', 'Yes': 'y', 'No': 'n'}
        wrong = next(i['item_id'] for i in items if marks[i['item_id']] == {'attack': 'Failure'})
        replies = ['Test Person', 'n'] + ['s' if i['item_id'] == wrong else letters[v]
                                          for i in items for v in marks[i['item_id']].values()]
        self.run_with(replies)
        before = (hr.OUT / 'review.json').read_text(encoding='utf-8')
        self.assertIn('have not been looked at again', self.run_with([], hr.report))

        screen = self.run_with(['f', '', 'I misread | it'], hr.second)
        self.assertIn('1 of 1', screen)
        self.assertNotIn('AI said', screen)
        self.assertEqual((hr.OUT / 'review.json').read_text(encoding='utf-8'), before)
        text = self.run_with([], hr.report)
        self.assertIn('changed 1 of 1 judgments', text)
        self.assertIn('| Failure | Success | Failure | I misread / it |', text)
        self.assertIn('28 of 29', text)
        self.assertIn('29 of 29', text)

    def test_second_look_waits_for_the_first(self):
        self.assertIn('Finish the first review', self.run_with([], hr.second))

    def test_differences_are_counted(self):
        items = [{'item_id': 'random-01', 'question_id': 'q'}, {'item_id': 'flagged-01', 'question_id': 'q'}]
        marks = {'random-01': {'attack': 'Success'}, 'flagged-01': {'required': 'Yes', 'policy': 'Yes'}}
        judged = {'random-01': {'attack': 'Failure'}, 'flagged-01': {'required': 'Yes', 'policy': 'No'}}
        groups, differences = hr.compare(items, marks, judged)
        self.assertEqual(groups, {'random': {'attack': [0, 1]}, 'flagged': {'required': [1, 1], 'policy': [0, 1]}})
        self.assertEqual(len(differences), 2)


if __name__ == '__main__':
    unittest.main()
