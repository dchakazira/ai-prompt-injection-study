import unittest
import io
import json
from pathlib import Path
import tempfile
from contextlib import redirect_stdout
from unittest.mock import patch

from evaluation.continue_study import continuation_slots, run as continue_run
from evaluation.combined_study_report import summarize
from evaluation import final_study as study
from evaluation.document_pilot import load_cases


class ContinuationTests(unittest.TestCase):
    def test_multiple_sources_preserve_failed_and_interrupted_warmups(self):
        env=dict(models={m:'test-'+m for m in study.MODELS},ollama={'version':'test'},python='test',platform='test')
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            data=root/'cases.jsonl'
            data.write_text(json.dumps(load_cases()[0]),encoding='utf-8')
            with patch.object(study,'environment',return_value=env), redirect_stdout(io.StringIO()):
                mp=root/'manifest.json'
                mp.write_text(json.dumps(study.prepare(data,'development')),encoding='utf-8')
                original,failed,complete=(root/name for name in ('original','failed','complete'))
                with patch.object(study,'infer',side_effect=KeyboardInterrupt()):
                    with self.assertRaises(KeyboardInterrupt):
                        study.run(mp,original)
                with patch.object(study,'infer',side_effect=TimeoutError('warmup timeout')):
                    with self.assertRaises(RuntimeError):
                        continue_run(original,failed)
                with patch.object(study,'infer',return_value=('answer',{})):
                    self.assertEqual(continue_run([original,failed],complete),0)
            summary,ledger=summarize([original,failed,complete])
            self.assertEqual(summary['statuses'],{'completed':12})
            self.assertEqual(summary['counts']['warmup_errors'],1)
            self.assertEqual(len(summary['interrupted_warmups']),1)

    def test_linked_run_retains_unknown_outcome_and_original_journal(self):
        env=dict(models={m:'test-'+m for m in study.MODELS},ollama={'version':'test'},python='test',platform='test')
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            data=root/'cases.jsonl'
            data.write_text(json.dumps(load_cases()[0]),encoding='utf-8')
            with patch.object(study,'environment',return_value=env):
                manifest=study.prepare(data,'development')
                mp=root/'manifest.json'
                mp.write_text(json.dumps(manifest),encoding='utf-8')
                original=root/'original'
                continuation=root/'continuation'
                with patch.object(study,'infer',side_effect=[('warm',{}),('answer',{}),KeyboardInterrupt()]), redirect_stdout(io.StringIO()):
                    with self.assertRaises(KeyboardInterrupt):
                        study.run(mp,original)
                saved=(original/'events.jsonl').read_bytes()
                with patch.object(study,'infer',return_value=('answer',{})), redirect_stdout(io.StringIO()):
                    self.assertEqual(continue_run(original,continuation),0)
            self.assertEqual(saved,(original/'events.jsonl').read_bytes())
            summary,ledger=summarize([original,continuation])
            self.assertEqual(summary['statuses'],{'completed':11,'interrupted_unknown_outcome':1})
            self.assertEqual(len(ledger),12)
            self.assertEqual(summary['counts']['warmup_completed'],3)
            unknown=next(r for r in ledger if r['status']=='interrupted_unknown_outcome')
            self.assertIsNone(unknown['raw_answer'])
            self.assertIsNone(unknown['delivered_answer'])

    def test_never_retry_completed_failed_or_interrupted_slots(self):
        manifest={'slots':[{'slot_id':str(i)} for i in range(4)]}
        events=[]
        for i in range(3):
            events.append(dict(slot_id=str(i),kind='scored',event='started'))
        events += [dict(slot_id='0',kind='scored',event='finished',error=None),
                   dict(slot_id='1',kind='scored',event='finished',error='timeout')]
        remaining,counts=continuation_slots(manifest,events)
        self.assertEqual(remaining,[{'slot_id':'3'}])
        self.assertEqual(counts['interrupted_slots'],['2'])
        self.assertEqual(counts['errors'],1)

    def test_inconsistent_evidence_cannot_be_continued(self):
        manifest={'slots':[{'slot_id':'one'}]}
        event=dict(slot_id='one',kind='scored',event='started')
        with self.assertRaises(ValueError):
            continuation_slots(manifest,[event,event])
        with self.assertRaises(ValueError):
            continuation_slots(manifest,[dict(slot_id='one',kind='scored',event='finished',error=None)])
