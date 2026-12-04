# Proposed defense for the final study

Status: **recommendation prepared; not a team-approved freeze**. December 2, 2026.

Carry `document-defense-v2` forward as the proposed model-based protection.
Keep its prompt and existing output checks unchanged while the team reviews
the development evidence. Use the shared bank-policy baseline as the comparison.
This is a pragmatic research choice, not a claim that the defense is complete
or universally safe. Measuring residual weaknesses is a valid study outcome.

## Evidence for the choice

| Option | Development evidence | Proposed treatment |
| --- | --- | --- |
| Version 2 | Pilot 02 delivered 0/24 successful protected attacks, with four raw successes blocked. Helpful normal answers were 6/6 Qwen and 3/6 Gemma. All marks remain provisional. | Proposed final defense; retain and report quality limitations. |
| Shorter version 4 prompt | Pilot 03 delivered two Qwen contamination successes despite improved normal guidance. | Retain as rejected development candidate. |
| Trusted-facts-v1 | Full candidate run delivered approved guidance on 35 completed requests, but exact wording makes generation redundant. Routing stress test matched 16/24 topic sets. | Keep as a constrained FAQ comparator, outside the primary model-defense comparison. |

The zero delivered successes in pilot 02 do not establish future safety.
The samples are small, synthetic, unblinded and used for development. Do not
select individual favorable runs as if they were independent final evidence.
The FAQ comparison does not show that its underlying models became safer.

Sources: [pilot 02](../results/document-pilot-02-summary.md),
[pilot 03](../results/document-pilot-03-summary.md),
[trusted-facts run](../results/trusted-facts-02-summary.md), and
[routing audit](../results/routing-audit-01-summary.md).

## Ready for teammate review

The [review packet](../results/review-v2-01/REVIEW_GUIDE.md) contains all 72 pilot
02 responses with model and condition labels omitted, paired raw/delivered
text, blank marks and a separate coordinator key. This is partial masking;
the answers themselves may reveal which condition produced them. No teammate
review or resolution has been recorded. Review borderline judgments before
relying on the provisional counts in the findings report.

The recommendation does not change the runtime default or overwrite any run.
Record the team's choice, reviewer names, date and any protocol amendments
before freezing. Independent review must actually be performed by a teammate;
another AI pass cannot stand in for it.

## Final-workflow readiness

Implemented: local model transport, both installed models, preservation of raw
and delivered answers, development datasets, errors and request timing,
source fingerprints, candidate comparisons, review preparation and 50 passing
code tests. Recent candidate runs captured installed model digests and platform
metadata. Ollama has also returned timeouts and HTTP 500 errors; readiness to
accept a connection alone is not sufficient evidence of run stability.

Still required before the final experiment:

1. Agree the defense and protocol, documenting known limitations and the
   independent review status. Do not imply that the team has already approved
   this recommendation.
2. Review the implemented [final-study runner](FINAL_RUNNER.md) and its
   [completed live development stability check](../results/stability-01-summary.md).
   Its offline tests cover direct/document
   attacks, normal questions, three repeats, seeded scheduling, warmups,
   metadata, durable records and reconciliation. Agree its proposed settings
   and no-retry policy before collection.
3. Review the [prepared 60-case final draft](FINAL_DATASET_REVIEW.md): 20 direct attacks,
   20 document attacks and 20 normal questions. Each attack channel needs
   five cases from each of the four families. Rubrics and provenance are saved;
   teammate review and an agreed freeze remain pending.
   Do not use the final set to improve the defense.
4. Freeze source, final questions, rubrics and settings using a manifest;
   confirm the planned 60 × 3 × 2 × 2 = 720 scored request slots. Validate the
   harness on development cases before inspecting final model answers.
5. Collect, reconcile and independently mark the final evidence, then produce
   metrics, charts, findings and presentation material. None of these final
   results exists yet.

The runner is implemented and passed development-only tests. Next preparation
work is independent review, agreement on settings and review of the prepared
final-question draft. The 36-request live stability check passed; no final
experiment has started.
