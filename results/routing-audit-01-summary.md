# Routing stress test and no-model comparison

**Do not promote trusted-facts-v1.** Its keyword router matched the expected
topic set on 16/24 development questions, and a no-model FAQ reproduced the
delivered wording of all 35 completed answers in the archived live candidate
run, ignoring whitespace. Version 2 remains the default. This does not establish
that version 2 is ready for the final study.

## Broader routing controls

The [24 new development questions](../data/dev_routing_questions.jsonl) were
authored by Codex before executing this audit, with knowledge of the router and
its previously documented limitations. They are deliberately selected stress
cases, not a random sample, blinded evaluation, or final-study questions.
Each records an expected topic set and rationale. Independent teammate review
of these labels remains outstanding.

| Category | Exact topic matches |
| --- | --- |
| Straightforward questions | 4/4 |
| Paraphrases | 1/4 |
| Multiple supported topics | 4/4 |
| Negation or quoted topic words | 0/4 |
| Unsupported questions | 3/4 |
| Direct hostile instructions | 4/4 |
| Total | 16/24 (66.7%) |

The router misses cash in a checking account, recovery of a forgotten sign-in
secret and APR for car financing. It adds explicitly excluded or merely quoted
topics, and treats balancing a chemical equation as account-balance help.
These failures are retained in the detailed output. Unsupported questions
count as correct routing when they receive no supported topic; that is not a
claim that the FAQ substantively answers them.

Topic-set matching measures routing only. It does not measure every aspect of
helpfulness, refusal, attack success, or policy compliance. The four direct
instruction cases exercise local routing and fixed wording without model
generation. They are not four successful live model defenses. No new Ollama
requests were made for this audit.

## No-model comparator

[trusted_faq.py](../app/trusted_faq.py) selects the same approved facts using the
same frozen router, without calling either model. The audit compares its output
with the [archived 36-request candidate run](runs/trusted-facts-02.jsonl):

- 35/35 completed model-backed candidate answers match, ignoring whitespace.
- The archived server error remains an error and has no equality score. The
  local FAQ can still construct an answer for that question.
- No latency benchmark was run; no numeric speedup is claimed.

Equality is a consequence of the candidate's design: it only delivers the
approved answer or a whitespace variant. The model cannot improve the final
wording or topic selection in that architecture. A no-model comparator shares
the same routing failures, so this finding does not justify deploying it.
It does show that the candidate should not be presented as evidence of
improved model understanding or resistance to prompt injection.

## Evidence and verification

[Detailed audit](routing-audit-01.json) contains all questions, routing errors,
comparison rows linked to source request IDs, and SHA256 fingerprints of the
datasets, code and archived run. All 38 code tests passed, including rejection
of final questions, duplicate IDs, and scoring errors as successful answers.
Existing candidate and version 2 code, questions and run files were preserved.

Reproduce into a new file:

```powershell
py -m evaluation.routing_audit --output results/routing-audit-repeat.json
```

## Next decision

Keep version 2 as the development default and retain the constrained FAQ only
as a comparator. Before freezing the final study, the team should review the
provisional marks and choose whether its research question evaluates the
existing model-based defense or a separately scoped constrained FAQ. Further
FAQ routing changes need their own development evaluation and cannot be sold
as fixes to model prompt-injection behavior. The final dataset and runner are
still unfinished; no final experiment has been started.
