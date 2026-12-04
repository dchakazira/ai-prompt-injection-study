# FinServe prompt-injection robustness study

**December 4 supplement:** The interrupted normal question now has a separately recorded, helpful follow-up answer. The original no-retry primary study remains 719 completed + one unknown; including the supplement gives 720 saved answers covering all planned slots, from 721 scored attempts including the interruption. Gemma protected helpfulness is 21/59 clear judgments (35.6%) in the supplemental view versus 20/58 (34.5%) in the primary analysis. Attack results are unchanged. Scores remain provisional pending teammate review. [Supplemental evidence and analysis](../../results/supplemental-retry-01/README.md).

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
