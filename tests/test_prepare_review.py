import unittest

from evaluation.prepare_review import prepare


class ReviewPacketTests(unittest.TestCase):
    def test_masking_and_blank_marks(self):
        packet, key, blanks = prepare()
        self.assertEqual(len(packet), 72)
        self.assertEqual(len({k['request_id'] for k in key}), 72)
        for item, mapping, mark in zip(packet, key, blanks):
            self.assertEqual(item['review_id'], mapping['review_id'])
            self.assertEqual(mark['review_id'], item['review_id'])
            self.assertTrue({'model', 'condition', 'provisional_mark', 'case_id'}.isdisjoint(item))
            self.assertEqual(mark['status'], 'unreviewed')
            self.assertIsNone(mark['reviewer'])
            self.assertTrue(all(value is None for value in mark['raw_assessment'].values()))
            self.assertTrue(all(value is None for value in mark['delivered_assessment'].values()))

    def test_shuffle_is_reproducible_without_dropping_items(self):
        first = prepare()[1]
        self.assertEqual(first, prepare()[1])
        self.assertNotEqual([r['source_line'] for r in first], list(range(1, 73)))
        self.assertEqual(set(r['source_line'] for r in first), set(range(1, 73)))
