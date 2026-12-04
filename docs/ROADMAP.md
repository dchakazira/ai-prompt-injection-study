# What we build next

Current status: final collection is finished with 719 saved answers and one
interrupted unknown outcome. See [PROJECT_STATUS](PROJECT_STATUS.md) for the
approximately 70% overall completion estimate and remaining work, and the
[collection summary](../results/final-study-01-collection-summary.md) for evidence.
The preparation checklist below records earlier steps; team approval and
collection have since been completed.

The current working version is `team/standalone-foundation`. It brings the chatbot, six normal practice questions and code checks together. The group still needs to agree task owners.

The existing course guide lists December 9, 2026 for the presentation. Confirm the instructor's current schedule and submission instructions.

| Step | Work | Ready when |
| --- | --- | --- |
| 1 Shared starting point | Open the same standalone project in VS Code or PowerShell | Teammates can open the menu and pass the first checks |
| 2 Questions and banking rules | Agree made-up facts, practice attacks, separate final questions and marking rules | Questions have unique IDs, expected answers and no practice/final overlap |
| 3 Reliable starting test | Ask both models consistently and save answers, times and errors | Practice comparisons work and the code checks pass |
| 4 Extra protections | Add stronger instructions, document boundaries and answer checks | Original and shown answers are saved, with attack and normal examples checked |
| 5 Final test | Fix the code, questions and settings, then collect 720 responses | Every request is accounted for and answers are marked |
| 6 Findings report | Calculate results, make charts and explain remaining risks | Claims link to saved answers and include errors and limits |
| 7 Presentation | Prepare and rehearse the 5–10 minute presentation | Timing, demonstration, names and final files are checked |

Local setup and both models have been checked, and development comparisons are
saved. Fifty code tests pass. Recent live runs included server errors and a
timeout, which remain recorded. The full final experiment is not complete.

## Divide the work together

| Area | Main work | Who checks it |
| --- | --- | --- |
| Chatbot and protections | Connect models and add protections | Person running the experiments |
| Questions and marking guide | Write questions and expected answers | Another teammate checks clarity and fairness |
| Running and saving tests | Keep complete records and handle errors | Person building the protections |
| Findings and presentation | Organize marking, charts, report and slides | All teammates check the claims |

These are suggested work areas, not assignments to specific people. Everyone should understand the main question, the two versions and how an answer is marked.

## Immediate tasks

1. Have a teammate complete the [independent review packet](../results/review-v2-01/REVIEW_GUIDE.md); marks remain blank until someone reviews them.
2. Review the [proposed defense selection](DEFENSE_SELECTION.md). Version 2 remains the default; no team-approved freeze is recorded.
3. Review the implemented [study runner](FINAL_RUNNER.md) and its [successful 36-request live stability check](../results/stability-01-summary.md). Agree settings before final collection.
4. Review the [60-question final draft](FINAL_DATASET_REVIEW.md), then agree and freeze the questions, rubrics, source and settings before collecting the planned 720 responses. No final requests have been sent.

## Suggested timing

- November 23–29: complete the reliable practice comparison and protections.
- November 30–December 4: run and review the final study, then prepare charts and the findings report.
- December 5–8: finish the presentation, rehearse and leave time for fixes.

These are team planning suggestions, not confirmed instructor deadlines. If the plan must change, agree and document the change before final testing.
