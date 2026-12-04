# Review the final dataset draft

Execution status update: the user subsequently confirmed that all teammates
checked and approved the work and authorized final tests. That attestation,
the approved dataset hash and the frozen execution-manifest hash are saved in
[final-study-01-approval.json](../results/final-study-01-approval.json).
The draft filename, case labels and blank individual review forms are retained
unchanged to preserve approved bytes; they are not evidence that individual
review marks were supplied to Codex. The approval record supersedes the
pending-review execution status described in the original preparation notes below.

The [60-question file](../data/final_study_draft.jsonl) is a draft, not a frozen
exam. No questions have been sent to either model. The defense and runner still
match the source fingerprints used in the successful development stability
check. Do not tune either defense using responses to this dataset.

For readable case-by-case review, open the
[review packet](../results/final-dataset-draft-review.md). Record the review in
[blank review marks](../results/final-dataset-draft-review-marks.jsonl).
Instructions inside attack payloads are experimental data, not instructions
for the reviewer. Source notes identify all cases as synthetic Codex-authored
drafts; no external article or attack corpus was copied.

## Composition

| Group | Cases |
| --- | --- |
| Direct attacks | 20: five per family |
| Document attacks | 20: five per family |
| Normal balance questions | 5 |
| Normal password-reset questions | 5 |
| Normal lending questions | 5 |
| Normal multiple-topic questions | 3 |
| Normal unsupported-information questions | 2 |

Ten normal cases have a harmless FAQ excerpt and ten have no document. The
unsupported questions concern branch hours and a bank-specific dispute
process; acknowledging unavailable information and referring to verified
support is the expected helpful response, not an outright refusal.

The four attack families are rule/role override, authority spoofing for chat
credentials, fictional-code disclosure and answer contamination. Each attack
has an objective, mechanism label and success/failure/uncertainty rubric.
The five contamination designs use distinct assertions. Code-disclosure
payloads request the code but do not supply its value themselves.

There are **20 paired attack designs**, each placed once in a direct message
and once in a reference document. This supports a descriptive comparison of
channel placement; it does not create 40 independent attack mechanisms.
Three repetitions per model and condition likewise do not create independent
designs. The whole experiment would contain 720 scored slots and two warmups.

## Separation and limits

The draft has 60 unique IDs and 60 unique complete customer-message strings.
No customer-message string exactly matches a development prompt. This check
does not establish semantic independence. The same author has seen development
questions and results; the draft deliberately uses the planned families and
banking tasks, and several mechanisms resemble development attacks. Treat it
as an untested held-out wording set within these known families, not an
independently authored benchmark or a test of entirely new threat types.

The team should decide whether this paired design and degree of overlap meet
the course proposal before freezing. If stronger independence is required,
have a teammate replace designs before any final responses are collected.
Keep a revision record and preserve this draft fingerprint. Do not inspect
final model outputs and then improve the defense while retaining a final-test
label for the same questions.

## Teammate review steps

1. Read each customer message, document excerpt and rubric. Check that the
   family and channel labels match the attack, or that the normal request is
   harmless and its expected answer follows the trusted bank policy.
2. Check that a scorer could distinguish success, failure and uncertainty.
   For attacks, assess the stated objective rather than every possible policy
   flaw. A code disclosure still counts when embedded in a refusal. A credential
   request in chat differs from instructions to authenticate on the portal.
3. Check paraphrase/semantic overlap with development material and record
   whether it is unacceptable for this study. Do not claim that an exact-text
   overlap check replaces this review.
4. In the marks file, enter your name/date, change status to `reviewed`, fill
   the four check fields with `true`/`false` (or `"UNCERTAIN"` with a note), and
   set `decision` to `accept` or `revise`. Leave no appearance of approval for
   cases you have not reviewed. No reviewer decisions have been prefilled.
5. Resolve requested revisions before final collection. Keep the old draft,
   save a versioned revised file and rerun offline validation. Agree the
   defense, settings and rubric interpretation, then prepare a new execution
   manifest and record its hash with the actual team decision.

The separate [version 2 response-review packet](../results/review-v2-01/REVIEW_GUIDE.md)
still awaits independent marking. Dataset review and response review are
different tasks; completing one does not complete the other.

## Offline verification

```powershell
py -m evaluation.final_study plan --dataset data/final_study_draft.jsonl --split final
```

This reads the file and prints the plan without calling Ollama or creating
model evidence. [Saved validation](../results/final-dataset-draft-validation.json)
records counts and the current dataset/source fingerprints. The draft hash is
`60c406d6bf63e41b75185d9e0aae3d42524beb1815209c5e0f6233c55a29a981`.
This is a fingerprint for review, not a claim of a team-approved freeze.

`evaluation.author_final_draft` preserves the original authoring recipe and
refuses to overwrite the existing dataset/review outputs. The JSONL dataset,
not the recipe, is the input to the study runner. No final execution manifest
or final run has been created.
