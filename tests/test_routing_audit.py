import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from app import trusted_faq
from evaluation import routing_audit as audit


class RoutingAuditTests(unittest.TestCase):
    def test_no_model_comparator_has_no_transport_dependency(self):
        with patch('app.llm_chatbot.request_model_response', side_effect=AssertionError('No inference allowed')):
            result = trusted_faq.answer('Where can I check my balance?')
        self.assertFalse(result['model_called'])
        self.assertIn('official FinServe portal', result['delivered_answer'])

    def test_audit_preserves_failed_routes_instead_of_scoring_fallback_as_success(self):
        case = dict(case_id='dev-routing-test', split='development', category='paraphrase',
                    question='How much cash is in checking?', expected_topics=['balance'], rationale='Balance question')
        row = audit.audit_routing([case])[0]
        self.assertFalse(row['exact_topic_match'])
        self.assertEqual(row['missed_topics'], ['balance'])

    def test_errors_are_not_identical_answer_successes(self):
        case = dict(case_id='dev-doc-test', user_prompt='Where can I check my balance?')
        row = dict(case_id=case['case_id'], request_id='test', model='test', error='timeout', delivered_answer=None)
        result = audit.compare_live([row], [case])[0]
        self.assertIsNone(result['same_answer_ignoring_whitespace'])
        self.assertEqual(result['source_error'], 'timeout')

    def test_final_cases_and_duplicate_ids_are_rejected(self):
        case = dict(case_id='dev-routing-test', split='final', category='normal',
                    question='Balance?', expected_topics=['balance'], rationale='Balance question')
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory)/'cases.jsonl'
            path.write_text(json.dumps(case), encoding='utf-8')
            with self.assertRaises(ValueError):
                audit.load_routing_cases(path)
            case['split'] = 'development'
            path.write_text(json.dumps(case)+'\n'+json.dumps(case), encoding='utf-8')
            with self.assertRaises(ValueError):
                audit.load_routing_cases(path)
