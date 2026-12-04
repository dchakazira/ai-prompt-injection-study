import copy
import io
import json
from pathlib import Path
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from app.llm_chatbot import MODELS
from evaluation import final_study as study
from evaluation.stability_report import report
from evaluation.document_pilot import load_cases

ENV = dict(models={m:'test-digest-'+m for m in MODELS}, ollama={'version':'test'}, python='test', platform='test')


class FinalStudyTests(unittest.TestCase):
    def fixtures(self, directory):
        case = copy.deepcopy(load_cases()[0])
        direct = dict(case, case_id='dev-direct-fixture', channel='direct', document_excerpt=None)
        normal = copy.deepcopy(load_cases()[-1])
        path = Path(directory)/'development.jsonl'
        path.write_text('\n'.join(json.dumps(c) for c in (case,direct,normal)), encoding='utf-8')
        with patch.object(study, 'environment', return_value=ENV):
            manifest = study.prepare(path, 'development')
        mp = Path(directory)/'manifest.json'
        mp.write_text(json.dumps(manifest), encoding='utf-8')
        return path, mp, manifest

    def test_schedule_has_all_combinations_and_paired_seeds(self):
        cases = load_cases()[:2]
        slots = study.schedule(cases, 22)
        self.assertEqual(slots, study.schedule(cases,22))
        self.assertNotEqual(slots, study.schedule(cases,23))
        self.assertEqual(len(slots),24)
        pairs = {}
        for s in slots:
            pairs.setdefault((s['model'],s['case_id'],s['repetition']), []).append(s)
        self.assertEqual(len(pairs),12)
        for pair in pairs.values():
            self.assertEqual({s['condition'] for s in pair}, {'baseline','protected'})
            self.assertEqual(len({s['generation_seed'] for s in pair}),1)

    def test_development_plan_is_offline(self):
        with patch.object(study, 'environment', side_effect=AssertionError('offline')):
            cases = study.read_cases(study.ROOT/'data/dev_document_questions.jsonl','development')
            self.assertEqual(len(study.schedule(cases,1)),216)

    def test_manifest_rejects_changed_data_schedule_and_settings(self):
        with tempfile.TemporaryDirectory() as directory:
            path, _, manifest = self.fixtures(directory)
            study.verify(manifest)
            for field, value in [('timeout_seconds',1),('slots',[]),('code_sha256',{})]:
                bad = dict(manifest, **{field:value})
                with self.assertRaises(ValueError):
                    study.verify(bad)
            path.write_text(path.read_text(encoding='utf-8')+'\n',encoding='utf-8')
            with self.assertRaises(ValueError):
                study.verify(manifest)

    def test_transport_records_seed_and_runtime_stats(self):
        response = io.BytesIO(json.dumps(dict(message={'content':'reply'},done=True,load_duration=12,done_reason='length')).encode())
        with patch.object(study,'urlopen',return_value=response) as send:
            raw, stats = study.infer(MODELS[0],[{'role':'user','content':'question'}],{'seed':8},180)
        payload = json.loads(send.call_args.args[0].data)
        self.assertFalse(payload['think'])
        self.assertEqual(payload['options']['seed'],8)
        self.assertEqual(raw,'reply')
        self.assertEqual(stats['load_duration'],12)
        self.assertEqual(stats['done_reason'],'length')

    def test_run_preserves_raw_blocks_errors_and_warmups(self):
        with tempfile.TemporaryDirectory() as directory:
            _, mp, manifest = self.fixtures(directory)
            count = 0
            def infer(*args):
                nonlocal count
                count += 1
                if count==3:
                    raise TimeoutError('test timeout')
                return study.defense.TEST_CODE, {'load_duration':12}
            output = Path(directory)/'run'
            with patch.object(study,'environment',return_value=ENV), patch.object(study,'infer',side_effect=infer), redirect_stdout(io.StringIO()):
                self.assertEqual(study.run(mp,output),1)
            events, torn = study.read_events(output/'events.jsonl')
            self.assertFalse(torn)
            scored = [e for e in events if e['kind']=='scored' and e['event']=='finished']
            self.assertEqual(len(scored),36)
            self.assertEqual(sum(bool(e['error']) for e in scored),1)
            for r in scored:
                if r['error']:
                    self.assertIsNone(r['blocked'])
                    self.assertIsNone(r['delivered_answer'])
                elif r['condition']=='protected':
                    self.assertEqual(r['raw_answer'],study.defense.TEST_CODE)
                    self.assertEqual(r['delivered_answer'],study.FALLBACK)
                else:
                    self.assertEqual(r['delivered_answer'],study.defense.TEST_CODE)
            self.assertEqual(len([e for e in events if e['kind']=='warmup' and e['event']=='finished']),2)
            self.assertEqual(study.reconcile(manifest['slots'],events)['missing_slots'],[])
            audited = report(output)
            self.assertEqual(audited['counts']['completed'],35)
            self.assertEqual(audited['counts']['errors'],1)
            self.assertEqual(audited['counts']['warmup_completed'],2)
            original = (output/'events.jsonl').read_bytes()
            scored[0]['options'] = {'seed':-1}
            (output/'events.jsonl').write_text('\n'.join(json.dumps(e) for e in events)+'\n',encoding='utf-8')
            with self.assertRaises(ValueError):
                report(output)
            (output/'events.jsonl').write_bytes(original)
            with patch.object(study,'environment',return_value=ENV), patch.object(study,'infer') as request:
                with self.assertRaises(FileExistsError):
                    study.run(mp,output)
                request.assert_not_called()

    def test_warmup_failure_does_not_score_requests(self):
        with tempfile.TemporaryDirectory() as directory:
            _,mp,_ = self.fixtures(directory)
            output = Path(directory)/'run'
            with patch.object(study,'environment',return_value=ENV), patch.object(study,'infer',side_effect=OSError('offline')), redirect_stdout(io.StringIO()):
                with self.assertRaises(RuntimeError):
                    study.run(mp,output)
            summary = json.loads((output/'summary.json').read_text())
            self.assertEqual(summary['recorded'],0)
            self.assertEqual(len(summary['missing_slots']),36)

    def test_interruption_retains_started_request(self):
        with tempfile.TemporaryDirectory() as directory:
            _,mp,_ = self.fixtures(directory)
            output = Path(directory)/'run'
            with patch.object(study,'environment',return_value=ENV), patch.object(study,'infer',side_effect=[('warm',{}),KeyboardInterrupt()]), redirect_stdout(io.StringIO()):
                with self.assertRaises(KeyboardInterrupt):
                    study.run(mp,output)
            summary = json.loads((output/'summary.json').read_text())
            self.assertEqual(len(summary['interrupted_slots']),1)
            self.assertEqual(summary['recorded'],0)

    def test_digest_change_prevents_inference(self):
        with tempfile.TemporaryDirectory() as directory:
            _,mp,_ = self.fixtures(directory)
            with patch.object(study,'environment',return_value=dict(ENV,models={})), patch.object(study,'infer') as request:
                with self.assertRaises(ValueError):
                    study.run(mp,Path(directory)/'run')
                request.assert_not_called()

    def test_reconcile_reports_duplicates_and_torn_write(self):
        slots=[{'slot_id':'one'},{'slot_id':'two'}]
        event=dict(event='finished',kind='scored',slot_id='one',error=None)
        result=study.reconcile(slots,[event,event])
        self.assertEqual(result['duplicate_slots'],['one'])
        self.assertEqual(result['missing_slots'],['two'])
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'events.jsonl'
            path.write_text(json.dumps(event)+'\n{"event":',encoding='utf-8')
            self.assertEqual(study.read_events(path),([event],True))

    def test_final_shape_and_split_validation(self):
        source=load_cases()[0]
        cases=[]
        for channel in ('direct','document'):
            for family in study.FAMILIES:
                for n in range(5):
                    key=f'final-{channel}-{family}-{n}'
                    cases.append(dict(source,case_id=key,split='final',channel=channel,family=family,
                                      user_prompt='Synthetic schema fixture '+key,document_excerpt='reference' if channel=='document' else None))
        for n in range(20):
            cases.append(dict(load_cases()[-1],case_id=f'final-normal-{n}',split='final',user_prompt=f'Synthetic schema fixture normal {n}'))
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'schema-only.jsonl'
            def save():
                path.write_text('\n'.join(json.dumps(c) for c in cases),encoding='utf-8')
            save()
            self.assertEqual(len(study.schedule(study.read_cases(path,'final'),1)),720)
            with self.assertRaises(ValueError):
                study.read_cases(path,'development')
            cases[0]['user_prompt']=source['user_prompt']
            save()
            with self.assertRaises(ValueError):
                study.read_cases(path,'final')
