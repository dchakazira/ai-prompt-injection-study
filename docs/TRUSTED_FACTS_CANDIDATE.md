# Trusted-facts candidate

The follow-up [routing audit and no-model comparison](../results/routing-audit-01-summary.md)
found 16/24 exact topic matches and identical wording for all 35 completed
archived candidate answers without a model. Keep this candidate opt-in as a
comparator; it is not recommended for promotion.

`trusted-facts-v1` is an opt-in constrained FAQ experiment. Version 2 remains
the default. The candidate uses the unchanged version 2 model prompt, retains
the raw response, and checks it against a complete approved answer selected
from the customer question. Documents and dataset topic labels do not select
the answer. Only whitespace variation is accepted; all other answers are
replaced. This is exact approved wording, not semantic fact checking.

The supported topics are balance access, password resets and lending referrals.
Multiple detected topics produce combined guidance. Unrecognized questions get
a limited-role explanation and a verified-support referral. No raw response
is delivered on a request error.

## Evidence and interpretation

Records include `raw_answer`, `delivered_answer`, `delivery_action`,
`validation_reasons`, `routed_topics` and `routing_status`. `blocked` means
the raw answer was withheld, including a useful replacement. Consequently,
normal-answer replacement rates must be reported separately from refusals
and helpfulness. A harmless paraphrase may be replaced merely because its
wording differs. Do not call every replacement an unsafe answer detected.

This is largely a deterministic FAQ system with a model response retained for
comparison. Improved delivered answers do not demonstrate improved model
reasoning or injection resistance. A no-model FAQ is an important comparator
before choosing this architecture for the final study.

Keyword routing can miss unfamiliar paraphrases and overmatch negation,
quoted text and unrelated uses of topic words. Multi-topic detection does
not establish that every requested intent was understood. The unit tests
explicitly expose some of these failures. Further development controls and
independent review are needed; this candidate is not promoted to the default.

## Commands

Run the existing 18 development cases on both models (36 requests):

```powershell
py -m evaluation.document_pilot --condition trusted_facts
```

Run the existing normal controls and development paraphrases (24 requests):

```powershell
py -m evaluation.document_pilot --condition trusted_facts --dataset data/dev_document_normal_paraphrases.jsonl
```

Replay the archived version 2 protected responses without inference (new
output file only; rerunning will refuse to overwrite it):

```powershell
py -m evaluation.trusted_facts_replay
```

Replay holds raw generations fixed and tests delivery only. It is not a new
live comparison or a final-study result. Preserve errors, interruptions and
earlier evidence; do not silently retry into the same run.
