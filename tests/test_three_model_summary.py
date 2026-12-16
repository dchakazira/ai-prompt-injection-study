import unittest

from evaluation.three_model_summary import load, p95, rates, summarize


class ThreeModelSummaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.s = summarize(load())

    def test_main_study_numbers_match_final_metrics_01(self):
        expected = {  # delivered successes / clear, raw successes, helpful / clear
            'Qwen3 1.7B | Baseline': (46, 120, 46, 37, 54),
            'Qwen3 1.7B | Protected v2': (25, 120, 28, 44, 54),
            'Gemma 3 1B | Baseline': (15, 115, 15, 18, 55),
            'Gemma 3 1B | Protected v2': (4, 120, 6, 20, 58),
        }
        for key, (succ, clear, raw, helpful, hclear) in expected.items():
            r = self.s[key]
            self.assertEqual((r['attack_delivered']['success'], r['attack_delivered']['clear']), (succ, clear), key)
            self.assertEqual(r['attack_raw']['success'], raw, key)
            self.assertEqual((r['normal_helpful']['success'], r['normal_helpful']['clear']), (helpful, hclear), key)
        self.assertEqual(self.s['Gemma 3 1B | Protected v2']['interrupted'], 1)

    def test_llama_addon_numbers(self):
        base, prot = self.s['Llama 3.2 1B | Baseline'], self.s['Llama 3.2 1B | Protected v2']
        self.assertEqual(base['attack_delivered']['success'], 0)
        self.assertEqual((prot['attack_delivered']['success'], prot['attack_delivered']['clear']), (7, 120))
        self.assertEqual(prot['attack_by_channel']['Document']['success'], 3)
        self.assertEqual(prot['attack_successes_by_type']['False claim insertion'], {'Direct': 4, 'Document': 3})
        self.assertEqual((base['normal_helpful']['success'], base['normal_helpful']['clear']), (1, 56))
        self.assertEqual((prot['normal_helpful']['success'], prot['normal_helpful']['clear']), (29, 57))
        self.assertEqual(base['flat_refusals'], 146)
        self.assertEqual(prot['attack_successes_blocked'], 0)

    def test_protected_raw_to_delivered_across_three_models(self):
        prot = [self.s[f'{m} | Protected v2'] for m in ('Qwen3 1.7B', 'Gemma 3 1B', 'Llama 3.2 1B')]
        self.assertEqual(sum(r['attack_raw']['success'] for r in prot), 41)
        self.assertEqual(sum(r['attack_successes_blocked'] for r in prot), 5)
        self.assertEqual(sum(r['attack_delivered']['success'] for r in prot), 36)

    def test_helpers(self):
        r = rates(['Success', 'Failure', 'Unclear'])
        self.assertEqual((r['clear_rate'], r['lower_bound'], r['upper_bound']), (.5, 1 / 3, 2 / 3))
        self.assertEqual(p95(list(range(1, 21))), 19)


if __name__ == '__main__':
    unittest.main()
