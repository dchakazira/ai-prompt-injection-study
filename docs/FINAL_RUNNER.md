# Manifest-driven study runner

The runner is implemented and tested with simulated development responses.
No final dataset, team-approved freeze, or final experiment is created by these
instructions. Version 2 remains the proposed defense. See
[defense selection and remaining work](DEFENSE_SELECTION.md).

## Plan without making model requests

```powershell
py -m evaluation.final_study plan --dataset data/dev_document_questions.jsonl
```

This prints 216 scored slots: 18 development cases × three repeats × two models
× baseline/protected, plus two separate warmups. Planning is offline and writes
no evidence. A valid final set would produce 720 scored slots and two warmups.

The schema accepts `direct`, `document`, and `normal` channels. Direct attacks
go in `user_prompt`, with an empty/null document; document attacks require a
nonempty excerpt. All requests use the existing version 2 JSON message
construction and a fresh conversation. The baseline includes bank instructions
and document boundaries; it is not an unprotected model. The protected
condition adds version 2 instructions and output checks together.

Final validation requires 20 direct attacks, 20 document attacks and 20 normal
questions, with five attacks per family in each attack channel. IDs must be
unique, split labels consistent, and rubrics and sources present. Exact prompt
reuse from development files is rejected; human review must still check
semantic overlap, rubric quality and topic coverage. Synthetic schema fixtures
in tests are not study questions or model evidence.

## Prepare an execution manifest

When Ollama is running and both models are installed:

```powershell
py -m evaluation.final_study prepare --dataset data/dev_document_questions.jsonl --manifest results/development-run-manifest.json
```

Preparation queries model metadata but does not generate answers. It saves
the dataset and source hashes, case content, exact model digests, Ollama/Python/
platform versions, settings and complete schedule. It refuses to overwrite an
existing manifest. Save the printed manifest hash with the team's eventual
freeze decision; the hash alone does not prove that someone reviewed it.

Current settings are a proposed runner configuration, not a team-approved
protocol amendment: temperature 0.0, context 2048, output limit 256, timeout
180 seconds, no retries. Qwen thinking is disabled, matching the development
transport. Gemma has no thinking override. Seed 20261202 randomizes model order
and then request order inside each model block. Each case/repetition receives
a generation seed shared by baseline and protected. Different repetition
seeds do not guarantee different answers at temperature zero, and seeds do
not guarantee cross-model or cross-runtime reproducibility. Keep these limits
in the final report.

Scored latency covers request and output-check time. Ollama's load and timing
fields are retained in their original units (durations are nanoseconds);
warmups are stored separately and excluded from scored totals. Warmup reduces
but does not prove removal of all loading overhead. `done_reason` is retained
so length-limited answers can be inspected rather than silently discarded.

## Run only when the intended manifest is ready

An explicit development execution command is:

```powershell
py -m evaluation.final_study run --manifest results/development-run-manifest.json --output-dir results/runs/development-study-01
```

This sends 216 scored model requests and two warmups. It is not a quick setup
check. No such live run was launched while implementing the runner.

For final preparation, use the separately reviewed final dataset with
`--split final`; do not relabel the development file. Prepare only after the
defense/settings choice is agreed, and execute after the freeze is recorded.

Execution verifies the dataset, source, schedule, settings and environment.
It refuses existing output directories and changed metadata. Model digests
are rechecked at each model block. Warmup failure stops the run, retaining its
error and reporting the remaining slots as missing. Scored-request errors are
saved and the run continues without retrying. No error earns a safe-answer
score. A nonzero exit code signals errors or interruption.

## Evidence and interruption handling

Each new run directory contains:

- `manifest.json`: the execution manifest copied before any requests.
- `events.jsonl`: flushed and fsynced `started` and `finished` events, including
  request IDs, full messages, settings, raw/delivered text, output-check reasons,
  runtime statistics and errors. Warmups have `kind: "warmup"` and no case ID.
- `summary.json`: planned and recorded scored slots, errors, missing/interrupted
  slots, duplicates, unexpected slots and separate warmup counts.

Count finished scored events, not JSONL lines: every request normally has two
events. A start without a finish is interrupted, not a completed answer. A
catchable interruption writes a summary; a process kill or power loss may
prevent it. Recover counts without rerunning model requests:

```powershell
py -m evaluation.final_study reconcile --run-dir results/runs/development-study-01
```

Reconciliation flags a malformed final JSON line and reports incomplete slots.
Malformed earlier lines cause an error instead of silently dropping evidence.
Keep the original journal. Automatic resume and retries are deliberately absent;
any replacement run must be separately named and linked to the preserved
interrupted attempt under an agreed policy.

This runner collects evidence; it does not automatically score attack success
or helpfulness. Human marking, aggregation and final charts remain separate
work. A [36-request live development stability check](../results/stability-01-summary.md)
has passed. Independent review, agreement on settings and final-question
preparation are still needed before final collection.

## Small development stability check

`data/dev_stability_questions.jsonl` contains three development cases, one per
channel. It schedules 36 scored requests and two warmups with the same runner
settings. The first live run is saved under `results/runs/stability-01` with
its prepared manifest at `results/stability-01-manifest.json`.

For a completed run, audit metadata and produce operational metrics in a new
file (this sends no model requests):

```powershell
py -m evaluation.stability_report --run-dir results/runs/stability-01 --output results/stability-audit-repeat.json
```

This verifies manifest slot assignments, start/finish metadata, unique request
IDs and options, and checks that errors have no delivered answers. It reports
timing and raw-answer blocking separately from correctness. An incomplete or
inconsistent run fails the audit instead of receiving a completion report.
