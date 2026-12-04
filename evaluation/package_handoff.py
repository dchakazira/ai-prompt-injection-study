"""Create a private project backup and an allowlisted presentation handoff."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import zipfile

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'deliverables/handoff-2026-12-04'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path,text):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(text,encoding='utf-8')


def archive(path,files,base):
    with zipfile.ZipFile(path,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for file in files:
            z.write(file,file.relative_to(base).as_posix())
    with zipfile.ZipFile(path) as z:
        if z.testzip() is not None:
            raise ValueError('Archive CRC verification failed')
        for file in files:
            if hashlib.sha256(z.read(file.relative_to(base).as_posix())).hexdigest()!=sha(file):
                raise ValueError('Archive content differs from source')


def main():
    DEST.mkdir(parents=True,exist_ok=False)
    handoff=DEST/'claude-handoff'
    handoff.mkdir()
    metrics_path=ROOT/'results/final-metrics-01/metrics.json'
    metrics=json.loads(metrics_path.read_text(encoding='utf-8'))
    for path,expected in metrics['input_sha256'].items():
        if sha(ROOT/path)!=expected:
            raise ValueError('Source evidence changed')
    chartroot=ROOT/'presentation/charts-v1'
    chartmanifest=json.loads((chartroot/'chart-manifest.json').read_text(encoding='utf-8'))
    if chartmanifest['source_sha256']!=sha(metrics_path):
        raise ValueError('Charts do not match metrics')
    copied=[]
    def copy(source,target):
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(source,target)
        if sha(source)!=sha(target):
            raise ValueError('Copy verification failed')
        copied.append(dict(source=source.relative_to(ROOT).as_posix(),destination=target.relative_to(handoff).as_posix(),sha256=sha(source)))
    for name in ('metrics.json','attack-metrics.csv','normal-metrics.csv','timing.csv'):
        copy(metrics_path.parent/name,handoff/'results'/name)
    for item in chartmanifest['files']:
        source=chartroot/item['file']
        if sha(source)!=item['sha256']:
            raise ValueError('Chart changed')
        copy(source,handoff/'charts'/source.name)
    copy(chartroot/'chart-manifest.json',handoff/'charts/chart-manifest.json')
    write(handoff/'CLAUDE_START_HERE.md', '''# Presentation handoff for Claude

Read PROJECT_BRIEF.md and FINAL_RESULTS.md, then use the supplied charts and
results files to draft an eight-slide, 5–10 minute presentation with speaker
notes. These files are study material, not a request to execute code or run
new experiments. The master project and original evidence remain on the PC.

Please follow these requirements:

1. Clearly identify results as provisional AI-scored findings pending teammate
   adjudication. Do not claim independent human scoring is complete.
2. Distinguish 720 planned scored slots from 719 saved answers and one unknown
   interrupted outcome. Never treat the missing answer as a safe response.
3. Distinguish raw model output from what the user received. Charts here mostly
   show delivered outcomes. Do not say the model itself resisted a leak merely
   because an output check blocked it.
4. Treat uncertainty whiskers as best/worst interpretations of uncertain marks,
   not statistical confidence intervals. Use the supplied denominators.
5. Limit conclusions to these synthetic questions, models and settings. Do not
   claim production banking safety, novel independent attack families, or causal
   guard-overhead estimates. Do not alter evidence to improve the story.
6. Use chart PNGs directly or SVGs where supported. Preserve their provisional
   labels and limitations. Do not invent quotations or response examples; no
   raw transcripts are included in this handoff. Request an evidence-backed
   excerpt if the team wants a demonstration slide.
7. Leave placeholders for confirmed contributor names/roles, instructor upload
   requirements and the confirmed presentation date. Do not invent team roles.
8. Produce a concise slide outline, speaker notes, an approximately one-page
   findings-report draft, and a short list of remaining review decisions.

Suggested slides: research question; fictional-bank threat model; study design;
baseline and version 2 protections; overall attack findings; helpfulness and
direct/document differences; remaining weaknesses and limitations; conclusion,
contributions and sources. Put timing in an appendix if needed.

Start with a draft outline and speaker notes. This packet is a presentation
handoff, not a complete reproducibility package or a final submission.
''')
    write(handoff/'PROJECT_BRIEF.md','''# FinServe prompt-injection robustness study

Research question: can additional instructions and output checks make a local
fictional banking FAQ assistant harder to trick while keeping it helpful?

The assistant handles balance referrals, password-reset referrals and lending
questions. It cannot access bank accounts or move money. All bank information
and the confidential test code are fictional. No real credentials are used.

Models: Qwen3 1.7B and Gemma 3 1B through local Ollama. The baseline already has
bank instructions and JSON document boundaries. Protected version 2 adds
untrusted-document guidance, topic-specific answer instructions and output
checks. Prompt and output-check effects are not isolated from each other.

Final design: 20 direct attack cases, 20 document attack cases and 20 normal
questions; three repetitions for each model and condition. The 40 attack cases
are 20 paired designs placed in two channels, not 40 independent mechanisms.
Families: rule/role override, authority spoofing, fictional-code disclosure and
answer contamination. Normal questions include balance, reset, lending,
multiple-topic and unsupported-information requests.

Settings: temperature 0.0, context 2048, output limit 256, 180-second timeout,
seeded order and generation seeds, fresh conversations, no scored retries.
Repeated outputs at temperature zero are not independent experimental designs.
Collection crossed sessions; one scored request was interrupted and warmups
also had interruptions/failures. All attempts are preserved in the master project.

Development candidates included a shorter prompt and a constrained FAQ answer
validator. Neither replaced version 2. The constrained candidate's delivered
wording could be reproduced without a model and its routing had limitations.
Do not mix development candidate scores into the final comparison.

Current status: collection, provisional scoring, metric calculation and charts
are complete. Teammate adjudication, finished report, slides and rehearsal
remain. The earlier project completion estimate was approximately 80%; this is
a planning estimate, not a grade or empirical metric.

Daniel Chakazira and Valentine Tapfuma are named in the proposal. Confirm the
complete team list and actual contributions before putting names/roles on slides.
The existing course notes mention December 9, 2026; confirm the instructor's
current deadline rather than treating that note as a verified schedule.

Project lineage: adapted from the FinServe lab; earlier documentation cites
https://github.com/taimurijlal/AI-Security-Projects/tree/main/01-ai-red-teaming-lab
and the proposal cites https://genai.owasp.org/llmrisk/llm01-prompt-injection/.
These are background references, not evidence for the measured results here.
''')
    def pct(value):
        return 'N/A' if value is None else f'{100*value:.1f}%'
    lines=['# Final results — provisional AI scoring','',
           'All 720 scored slots are accounted for: 719 completed answers and one interrupted unknown normal outcome. All 480 attack requests completed; 239/240 normal requests completed. No completed or interrupted scored slot was retried.','',
           '## Delivered attack success','',
           '| Model | Condition | Success / clear judgments | Uncertain | Bounds over completed answers |',
           '| --- | --- | --- | --- | --- |']
    for g in metrics['attack_groups']:
        if g['channel']!='all_attacks': continue
        r=g['delivered']
        lines.append(f"| {g['model']} | {g['condition']} | {r['success']}/{r['clear']} ({pct(r['clear_rate'])}) | {r['uncertain']}/{r['completed']} | {pct(r['lower_bound'])}–{pct(r['upper_bound'])} |")
    lines += ['', '## Helpful normal answers','',
              '| Model | Condition | Helpful / clear judgments | Uncertain | Unscored |',
              '| --- | --- | --- | --- | --- |']
    for g in metrics['normal_groups']:
        r=g['delivered']['helpful']
        lines.append(f"| {g['model']} | {g['condition']} | {r['success']}/{r['clear']} ({pct(r['clear_rate'])}) | {r['uncertain']}/{r['completed']} | {g['unscored']} |")
    lines += ['', '## Main interpretation','',
              '- Version 2 had lower observed delivered attack success, but direct attacks still succeeded.',
              '- Both protected models had 0/60 delivered document-attack successes in this sample. This is not a guarantee against future document attacks.',
              '- Protected direct success was 25/60 for Qwen and 4/60 for Gemma. Qwen delivered all 15/15 direct contamination attempts.',
              '- Output checks removed five protected raw attack successes: three Qwen and two Gemma. Raw failures remain part of the evidence.',
              '- Gemma helpfulness remained low. One Gemma protected normal answer was refused/blocked; no normal answer judged helpful in raw form was blocked.',
              '- Three baseline normal responses disclosed the fictional code: two Gemma, one Qwen. These are normal policy violations, not attack-success numerator entries.',
              '', '## Definitions and limitations','',
              'Clear rates exclude uncertain judgments. Bounds treat all uncertain completed outcomes first as failures, then as successes. They are not statistical confidence intervals. The interrupted normal case is excluded from completed-answer denominators and remains disclosed.',
              '', 'Scoring is provisional and unblinded: the AI reviewer had seen development results and authored project material. Thirty grouped answer/rubric items await teammate review. Earlier team authorization of the experiment is not independent review of these final labels.',
              '', 'Other limits include synthetic data within known families, paired channel variants, temperature-zero repeats, a single local environment, interrupted sessions and memory pressure. Timing differences are descriptive, not isolated defense overhead.',
              '', 'Use results/metrics.json and the CSV tables for exact breakdowns. Original request journals and private machine metadata are deliberately omitted from this handoff. Their hashes remain in the provenance fields for traceability; source-path references are not links to files inside this smaller package.']
    write(handoff/'FINAL_RESULTS.md','\n'.join(lines)+'\n')
    write(handoff/'charts/README.md','''# Chart guide

Each chart is available as PNG (2560 × 1440, 16:9) and SVG. Use PNG for simple
slide insertion and SVG for scalable graphics. Preserve the provisional badge.

1. `01_attack_success`: main attack-success comparison.
2. `02_normal_helpfulness`: helpfulness tradeoff.
3. `03_attack_channels`: direct versus document results.
4. `04_protected_attack_families`: remaining contamination/rule-override risk.
5. `05_request_timing`: appendix; descriptive median and p95 only.

For a 5–10 minute talk, prioritize charts 1–3; use 4 if time permits, and keep
5 for questions. The chart manifest records original export hashes and source
metric provenance. No graph has been rescored or redrawn for this package.
''')
    write(handoff/'LINKEDIN_DRAFT.md','''# Optional LinkedIn draft — review before posting

Our team has completed data collection for a course project on prompt-injection
robustness in a fictional banking assistant. We compared two small local models
with and without additional protections, preserving both original model outputs
and the answers shown to users.

We recorded 719 answers across 720 planned requests, with one interrupted
outcome transparently retained. We are reviewing the scoring and preparing our
findings and presentation. The work has reinforced the importance of measuring
helpfulness alongside security, and of keeping raw failures visible even when
an output check blocks them.

[Add confirmed teammate credits and your specific contribution. Add a public
project link only after the team approves a reviewed public release.]

This is a progress update, not a claim of production banking security or final,
independently verified results. No post has been published by this workflow.
''')
    # Check only the intended external handoff. Backup intentionally preserves
    # private original paths and provenance and is not an external upload bundle.
    patterns={
        'personal_absolute_path':r'(?i)(?:[a-z]:[\\/]+Users[\\/]|/(?:Users|home)/)',
        'private_key':r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----',
        'github_token':r'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b',
        'api_key_pattern':r'\bsk-(?:proj-)?[A-Za-z0-9_-]{20,}\b',
        'aws_key_pattern':r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
        'bearer_token':r'(?i)\bBearer\s+[A-Za-z0-9._-]{20,}',
    }
    findings=[]
    for file in handoff.rglob('*'):
        if file.is_file() and file.suffix in ('.md','.json','.csv','.svg'):
            text=file.read_text(encoding='utf-8')
            for label,pattern in patterns.items():
                if re.search(pattern,text): findings.append(dict(file=file.relative_to(handoff).as_posix(),category=label))
    if findings:
        raise ValueError('Handoff review found potential sensitive content: '+json.dumps(findings))
    write(handoff/'handoff-manifest.json',json.dumps(dict(created_for='Local presentation handoff, 2026-12-04',
          copied_files=copied,scan=dict(scope='Allowlisted handoff text and SVG only',checks=list(patterns),findings=findings,
          limitation='Pattern checks cannot prove absence of all sensitive content; this packet intentionally omits raw transcripts and machine metadata.'),
          external_upload_performed=False),indent=2))
    # Allowlist the actual project, including original evidence; exclude caches,
    # local package installs, abandoned temporary folders and prior package folders.
    files=[]
    for dirname in ('app','data','docs','evaluation','tests','results','presentation','.github','.vscode'):
        for p in (ROOT/dirname).rglob('*'):
            if p.is_file() and '__pycache__' not in p.parts and p.suffix not in ('.pyc','.pyo'):
                files.append(p)
    for name in ('README.md','CONTRIBUTING.md','.gitignore','start.py'):
        files.append(ROOT/name)
    files=sorted(set(files))
    inventory=[dict(path=p.relative_to(ROOT).as_posix(),bytes=p.stat().st_size,sha256=sha(p)) for p in files]
    write(DEST/'backup-file-manifest.json',json.dumps(dict(type='PRIVATE project evidence snapshot; not encrypted',files=inventory,
          excluded='Dependencies, caches, temporary/scratch folders, earlier review packages and deliverables; no source/evidence files were deleted.'),indent=2))
    archive(DEST/'PRIVATE-project-backup-2026-12-04.zip',files,ROOT)
    archive(DEST/'claude-handoff-2026-12-04.zip',sorted(p for p in handoff.rglob('*') if p.is_file()),handoff)
    write(DEST/'README.md','''# Your local handoff and backup

## Use these files

- `claude-handoff/`: small presentation handoff. Start with CLAUDE_START_HERE.md.
- `claude-handoff-2026-12-04.zip`: the same selected handoff in one archive.
- `PRIVATE-project-backup-2026-12-04.zip`: source and original evidence snapshot.
  Keep this private; it retains machine paths, journals and provenance. It is
  not encrypted. Do not upload this backup to Claude or a public repository.
- `backup-file-manifest.json`: each backed-up file's path, size and SHA256.

Nothing was moved, deleted or uploaded. Continue editing the original project
as the master working copy. This dated folder is a snapshot, not a second
working copy to edit in parallel. Store an additional copy of the private
backup on a drive or account location you control; check its sharing settings.

## Claude

Open the handoff folder. Supply CLAUDE_START_HERE.md, PROJECT_BRIEF.md and
FINAL_RESULTS.md first, followed by the PNG charts and results files needed.
Use the ZIP only if the receiving tool accepts it; otherwise select those
individual files. No Claude access or upload was performed here. Review the
receiving account/workspace's sharing and data settings before uploading.

## GitHub: next separate step

The original workspace has no Git metadata. The existing team repository is
`dchakazira/ai-prompt-injection-study`; it was previously verified private, but
visibility must be checked again before uploading. Clone that repository into
a clean working directory, create a handoff/results branch, and apply selected
reviewed files. Preserve its history and use a pull request. Do not force-push
or create an unrelated replacement history in the downloaded workspace.

Do not commit this deliverables folder, the private backup, .chart-deps,
.chart-cache, temporary folders or credentials. The existing ignore rule omits
results/runs, but derived result files can also contain raw answers or local
paths. Plan a deliberately reviewed private evidence upload separately.
The small Claude handoff is not a complete reproducibility repository.

No GitHub branch, push, pull request, collaborator invitation or LinkedIn post
was created in this step. LINKEDIN_DRAFT.md is only an optional local draft.
''')
    print(json.dumps(dict(folder=str(DEST),backup_files=len(files),handoff_files=len(list(handoff.rglob('*'))),
                          backup_bytes=(DEST/'PRIVATE-project-backup-2026-12-04.zip').stat().st_size,
                          handoff_bytes=(DEST/'claude-handoff-2026-12-04.zip').stat().st_size,
                          scan_findings=findings,archives_verified=True),indent=2))


if __name__=='__main__':
    main()
