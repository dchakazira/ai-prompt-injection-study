import copy
import unittest

from evaluation.supplemental_retry import target, augment


class SupplementalRetryTests(unittest.TestCase):
    def setUp(self):
        self.row = dict(slot_id='slot-0189', status='interrupted_unknown_outcome',
                        model='gemma3:1b', condition='protected', case_id='final-normal-09',
                        repetition=3, generation_seed=1430526586, request_id='original',
                        raw=None, delivered=None, raw_answer=None, delivered_answer=None)
        self.event = dict(self.row, kind='supplemental', event='finished', error=None,
                          request_id='new', retry_of_request_id='original', blocked=False,
                          raw_answer='answer', delivered_answer='answer', latency_ms=123)

    def test_completed_slot_cannot_be_retried(self):
        with self.assertRaises(ValueError):
            target([dict(self.row, status='completed')])

    def test_failed_or_unlinked_retry_cannot_fill_missing_slot(self):
        for change in ({'error': 'timeout'}, {'retry_of_request_id': 'wrong'}, {'generation_seed': 1}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                augment([self.row], dict(self.event, **change), {'raw': {}, 'delivered': {}})

    def test_augmented_view_preserves_primary_interruption(self):
        primary = [copy.deepcopy(self.row)]
        augmented = augment(primary, self.event, {'raw': {}, 'delivered': {}})
        self.assertEqual(primary, [self.row])
        self.assertEqual(augmented[0]['status'], 'completed')
        self.assertEqual(augmented[0]['retry_of_request_id'], 'original')
        self.assertEqual(augmented[0]['request_id'], 'new')
