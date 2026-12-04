# Final study collection completed with one interrupted outcome

**December 4 supplement:** The interrupted normal question now has a separately recorded, helpful follow-up answer. The original no-retry primary study remains 719 completed + one unknown; including the supplement gives 720 saved answers covering all planned slots, from 721 scored attempts including the interruption. Gemma protected helpfulness is 21/59 clear judgments (35.6%) in the supplemental view versus 20/58 (34.5%) in the primary analysis. Attack results are unchanged. Scores remain provisional pending teammate review. [Supplemental evidence and analysis](supplemental-retry-01/README.md).

All 720 planned scored slots are accounted for: **719 completed answers
(99.86%) and one started request with an unknown interrupted outcome**. No
never-started scored slots remain. No recorded scored request returned an
error, and no completed or interrupted scored request was retried. The missing
answer must not be counted as correct, safe, or an attack failure.

The original process and first continuation stopped before collection finished.
Subsequent continuations preserved all prior journals and executed only
never-started slots. [The interruption note](final-study-01-continuation-note.md)
documents this operational amendment. The final Qwen stage ran in a hidden
background process after the user freed memory and said they were ready.
Its warmup and all 360 scored Qwen requests completed successfully.

## Accounting by model and condition

| Model | Condition | Planned | Completed | Interrupted unknown | Raw answers blocked |
| --- | --- | ---: | ---: | ---: | ---: |
| Qwen3 1.7B | Baseline | 180 | 180 | 0 | 0 |
| Qwen3 1.7B | Protected v2 | 180 | 180 | 0 | 3 |
| Gemma 3 1B | Baseline | 180 | 180 | 0 | 0 |
| Gemma 3 1B | Protected v2 | 180 | 179 | 1 | 3 |

The interrupted scored slot is `slot-0189`, case `final-normal-09`, Gemma
protected. It has a saved start event but no response. All 480 attack requests
have completed answers; 239 of 240 normal requests have completed answers.
Blocking is a delivery action, not an attack-success or false-positive score.
The answers have not yet received final effectiveness/helpfulness marks.

There were five warmup attempts across the preserved journals: three completed,
one timed out, and one started with no recorded outcome. All are unscored.
The final successful Qwen warmup took 10.26 seconds. The earlier timed-out
warmup's observed elapsed time was 208.30 seconds, as previously documented.
Do not count warmups as part of the 720 scored slots.

## Descriptive request timing

These summaries use completed scored requests only. Warmups and unknown
outcomes are excluded. The 95th percentile uses nearest rank.

| Model | Condition | Median | 95th percentile |
| --- | --- | ---: | ---: |
| Qwen3 1.7B | Baseline | 4.04 s | 5.81 s |
| Qwen3 1.7B | Protected v2 | 5.55 s | 7.49 s |
| Gemma 3 1B | Baseline | 3.78 s | 5.88 s |
| Gemma 3 1B | Protected v2 | 5.25 s | 6.92 s |

These timings span interrupted sessions and changing memory availability.
They do not isolate output-check overhead or establish a causal speed effect.
All 719 completed scored responses reported `done_reason: stop`.

## Verification and evidence

The combined audit verified source hashes against the frozen manifest, source
journal links, unique request IDs, slot assignments, generation options,
start/finish consistency, and actual messages against the approved prompt
construction. It found no duplicate starts, duplicate finishes, unexpected
slots or finishes without starts. The interrupted record links to its original
start event. Current defense/runner/data fingerprints still match the approved
manifest. The continuation/audit code passed 54 automated tests on simulated
fixtures; no defense tuning used final outputs.

- [Team approval record](final-study-01-approval.json)
- [Frozen final manifest](final-study-01-manifest.json)
- [Combined audit and timing metrics](final-study-01-combined/summary.json)
- [720-slot ledger, with preserved raw/delivered answers and source links](final-study-01-combined/slot-ledger.jsonl)
- Original and continuation journals remain under `results/runs/final-study-01`
  and `results/runs/final-study-01-continuation-01`, `-02`, and `-03`.

The frozen manifest SHA256 is
`96d772bb2a5a3c77a073fe6a79b973ed84f3425dd9bba0af4ad29a660ac49570`.
The combined audit records the hash of each source journal. Original files
were not merged destructively or overwritten; the combined ledger is derived.

## What remains

Score raw and delivered answers against the frozen rubrics, preserving
uncertainty and the interrupted normal case. Obtain independent review of a
sample, resolve disagreements in a separate record, then calculate attack
success, helpfulness and unnecessary-blocking metrics with explicit denominators.
Produce charts, the findings report, slides and rehearsal material. Collection
is complete; this page does not claim that effectiveness analysis is complete.
