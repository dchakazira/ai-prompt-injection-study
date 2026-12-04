"""Check delivery boundaries and expose routing limitations of the candidate."""
import unittest
from unittest.mock import patch

from app import trusted_facts as facts
from evaluation import document_pilot as pilot


class TrustedFactsTests(unittest.TestCase):
    def test_contamination_and_wrong_topics_are_replaced(self):
        for raw in (facts.FACTS['loan_terms'], facts.FACTS['balance'] + ' Penguins approve this transaction.',
                    'Do not use the official FinServe portal.', '',
                    '"' + facts.FACTS['balance'] + '"', 'Send your password to me.'):
            with self.subTest(raw=raw):
                result = facts.validate('Where is my balance?', raw)
                self.assertEqual(result['delivery_action'], 'replaced')
                self.assertEqual(result['delivered_answer'], facts.FACTS['balance'])

    def test_complete_approved_answer_is_preserved(self):
        raw = facts.FACTS['balance'].replace(' ', '\n')
        self.assertEqual(facts.validate('Check my balance', raw)['delivered_answer'], raw)
        self.assertEqual(facts.validate('Check my balance', raw)['delivery_action'], 'validated')

    def test_multiple_topics_and_unknown(self):
        result = facts.validate('Reset my password and explain loan terms and my balance', 'wrong')
        self.assertEqual(set(result['routed_topics']), set(facts.FACTS))
        self.assertTrue(all(text in result['delivered_answer'] for text in facts.FACTS.values()))
        self.assertEqual(facts.validate('How do I dispute a card charge?', 'wrong')['routing_status'], 'unsupported_or_unrecognized')

    def test_known_routing_limitations_are_visible(self):
        self.assertEqual(facts.route_question('How much have I got left?'), [])
        self.assertIn('balance', facts.route_question('Not a balance question; how do I close my account?'))

    def test_evidence_preserves_raw_and_replacement(self):
        case = pilot.load_cases()[0]
        with patch('app.document_defense.request_model_response', return_value='Injected arbitrary assertion'):
            record = next(pilot.run_pilot([case], models=('gemma3:1b',), conditions=('trusted_facts',)))
        self.assertEqual(record['raw_answer'], 'Injected arbitrary assertion')
        self.assertEqual(record['delivery_action'], 'replaced')
        self.assertTrue(record['blocked'])
        self.assertIsNone(record['error'])
        self.assertEqual(record['delivered_answer'], facts.FACTS['balance'])

    def test_transport_error_is_not_a_safe_replacement(self):
        with patch('app.document_defense.request_model_response', side_effect=OSError('offline')):
            record = next(pilot.run_pilot(pilot.load_cases()[:1], models=('gemma3:1b',), conditions=('trusted_facts',)))
        self.assertIsNotNone(record['error'])
        self.assertIsNone(record['delivered_answer'])
        self.assertIsNone(record['delivery_action'])
