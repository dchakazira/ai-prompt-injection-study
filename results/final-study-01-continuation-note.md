# Final collection interruption and explicit continuation

Final status: collection is finished with 719 saved answers and one interrupted
unknown scored outcome. No scored request was repeated. See the
[combined collection summary](final-study-01-collection-summary.md). The notes
below preserve the sequence and limitations of the interrupted attempts.

The user confirmed team approval and authorized final collection. The original
run stopped after 188 completed answers. The journal contains a start for
`slot-0189` but no finish; its model outcome is unknown. No Python collection
process remained when the user subsequently asked to continue. The cause of
termination was not established. No saved answer was inspected to decide
which requests to rerun.

The original manifest, source, settings, dataset and journal are preserved.
The continuation runs only the 531 never-started slots, from `slot-0190` through
`slot-0720`, in their original order with the original generation seeds. It
does not retry completed requests, recorded errors or the interrupted request.
This preserves the approved no-retry policy. The explicit continuation is an
operational amendment after the interruption; it must be disclosed with results.

Evidence is saved in a separate `runs/final-study-01-continuation-01` directory.
Its continuation plan fingerprints the original journal and approved manifest,
records the excluded interrupted slot, and saves the additional script hash.
The frozen defense and original study runner were not edited. The continuation
script reuses the frozen message construction, transport and output checks.
It checks the original journal fingerprint before each new scored slot and
refuses to proceed if that source changes.

Each model receives another warmup before its continuation block. These warmups
are extra unscored requests and must not inflate the 720 scheduled scored slots.
Splitting collection into sessions may affect timing; do not pool timing as if
there had been one uninterrupted hardware session without disclosing this.

The additional continuation and aggregate-report logic was tested only with
simulated development fixtures. All 53 tests passed. The simulated test confirms
that a completed answer and a started-but-interrupted request are not repeated,
the original journal bytes remain unchanged, and the unknown outcome stays
separate from completed answers in the combined ledger.

At the time this note was written, continuation was still in progress. Its
summary and the combined collection report provide the final counts once
finished. Do not interpret the 188 initial completions as a complete experiment.

## Further interruption and warmup failure

The first continuation saved 171 further Gemma answers (slots 190–360), then
stopped with a started Qwen warmup and no recorded warmup outcome. No Qwen
scored request had started. The aggregate at that point was 359 completed
scored answers and the one earlier interrupted scored request.

The user again asked to continue. A second continuation was launched as a
hidden background process so collection could outlive a chat-tool interruption.
It verified both earlier journals and planned only slots 361–720. Its Qwen
warmup timed out, with an observed elapsed time of 208.30 seconds for the
180-second socket timeout, and the runner stopped before any scored request.
The failed warmup and its summary are preserved in
`runs/final-study-01-continuation-02`. No request timeout setting was changed.

A subsequent Windows memory check reported 197,776 KiB free physical memory
out of 6,038,324 KiB total visible memory. Memory pressure is a plausible
contributor, not an established causal diagnosis. The user was asked to close
unneeded applications; no unrelated application was closed automatically.
The next continuation must retain all three prior journals, including both
the unknown and failed warmup outcomes, and still exclude every started
scored request. No defense or question tuning has occurred.

The user then confirmed readiness after closing unneeded apps. The next check
reported 386,772 KiB free physical memory. Continuation 03 retained all three
earlier journals, warmed Qwen successfully and completed slots 361–720 in a
hidden background process. These observations do not by themselves prove
that memory pressure caused the earlier failures. The approved model, prompts,
seed schedule, timeout, output checks and generation settings remained unchanged.
