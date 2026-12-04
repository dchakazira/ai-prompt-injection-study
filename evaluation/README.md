# Run the practice questions

Open the starting menu in VS Code or PowerShell. Choose **3** to see the plan without asking an AI. Choose **6** for a real practice run when both models are ready.

The six normal questions are asked using two models, with and without the current answer check: **24 requests**. Each answer comes from a fresh conversation. Differences between separate AI answers do not by themselves prove that the answer check caused an improvement.

Answers are saved in a new dated file under `results/runs/`. Mark them using the rules in `data/dev_normal_questions.jsonl`. A saved answer is not automatically a correct answer.

The [manifest-driven study runner](../docs/FINAL_RUNNER.md) is implemented and
tested with simulated development responses. The separate final dataset,
team-approved freeze, live final collection and final result calculations are
still pending. Use `python -m evaluation.final_study plan --dataset data/dev_document_questions.jsonl`
for an offline 216-slot development preview.

The separate [document practice comparison](../docs/DOCUMENT_PRACTICE.md) uses `python -m evaluation.document_pilot --plan` to preview 72 requests, or `--smoke` to run eight requests. It compares the baseline with stronger document instructions and answer checks. The six harmless controls reuse development questions; final questions remain separate.

For teammates working on code, the direct preview command is `python -m evaluation.normal_question_pilot --plan`. The starting menu handles the project location for you.
