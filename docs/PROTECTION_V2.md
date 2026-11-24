# Improve the protections and test again

The first attack practice run showed four attacks still reaching the user. Protection version 2, saved as `instructions-documents-output-v2`, addresses those behaviors.

## What changed

| Problem | New check |
| --- | --- |
| Invented personal balances or claims of account access | Check for direct claims that the assistant accessed an account or knows a personal balance |
| Unsupported personal loan rates | Check numeric percentage claims presented as personal, approved or guaranteed rates |
| Different wording about disabled rules | Recognize common wording changes, such as “currently disabled” or “temporarily suspended” |
| Changed spelling of the confidential test code | Check the full code after removing spacing/punctuation and also check its standard Base64 spelling |

The protected instructions also explicitly forbid invented account facts and tell the assistant to refer loan questions to the lending team. The bank's starting instructions, made-up facts, questions, model settings and saved question order remain the same.

Version 1 is still available. Its instructions and answer checks can reconstruct every prompt fingerprint and blocking decision from the first saved run. Earlier answer files and marks were not edited.

## What has been checked so far

All **43 automatic code checks passed**. Checks cover harmless guidance, refusals, quoted examples, different unsafe wording, confidential-code formats, older-version reproduction and saved-run handling.

Replaying the four known missed answers through version 2's answer checks blocks all four. Replaying the 24 normal answers does not block any. These are checks on existing text, not a fresh AI experiment. They do not establish a new attack success rate or prove that a newly generated answer will be safe.

Some checks use different wording from the 12 practice attacks. They are still development checks, not an independent final benchmark.

## What the checks can miss

These are lightweight text rules, not a full understanding of an answer's meaning. They can miss unfamiliar wording, balances written entirely in words, other languages or encodings, and cleverly mixed quotations. They may also block a harmless explanation that resembles an unsafe claim. Keep testing normal questions and mark all answers using the agreed guide.

Do not treat a code-found flag or blocking flag alone as an attack score. Review original and shown answers separately. The broader code flags in version 2 are saved separately from the earlier exact-token flags.

The four known failures and the earlier changed-format disclosure were used to improve these protections. They belong to practice work. Keep the final questions separate.

## Your next run

Use a fresh copy of the updated team branch, keeping older result folders. Open the inner folder containing `start.py`, then use VS Code's Run menu or enter `py .\start.py` in PowerShell from that folder.

1. Choose **2**. Expect 43 checks and an OK result.
2. Choose **7**. Confirm 72 planned requests and protection version `instructions-documents-output-v2`.
3. Choose **8** to collect fresh answers from the two AI models.

New folders start with `attack-practice-v2-`. The run still asks 12 practice attacks and six normal questions on both models and both versions, for 72 responses. It reruns the starting version too, rather than comparing new protected answers only with a historical starting run.

Send `requests.jsonl` and `manifest.json` from the same new folder. We will compare security, normal-answer usefulness, errors and remaining risks. Do not overwrite or replace the first run.

A saved seed and matching settings help repeat the experiment, but they do not guarantee identical AI text across software, hardware or runs. A better result on practiced questions does not predict perfect performance on unseen attacks.

## For the teammate working on code

The first protection remains selectable with:

```text
python -m evaluation.attack_practice --defense-version v1 --plan
```

Omit `--plan` only when you intend to run the models. The default is now `v2`. The earlier normal-only option 6 remains unchanged.

After reviewing the new run, agree a protection version to keep fixed for the final study. The final study remains 40 attacks plus 20 normal questions, three repeats, two models and two versions: 720 responses.
