# Run the practice questions

Open the starting menu in VS Code or PowerShell. Choose **3** to see the plan without asking an AI. Choose **6** for a real practice run when both models are ready.

The six normal questions are asked using two models, with and without the current answer check: **24 requests**. Each answer comes from a fresh conversation. Differences between separate AI answers do not by themselves prove that the answer check caused an improvement.

Answers are saved in a new dated file under `results/runs/`. Mark them using the rules in `data/dev_normal_questions.jsonl`. A saved answer is not automatically a correct answer.

The full final test with 40 attacks, 20 normal questions, three repeats and final result calculations is still to build.

For teammates working on code, the direct preview command is `python -m evaluation.normal_question_pilot --plan`. The starting menu handles the project location for you.

## New attack comparison

Use menu option 7 to preview 12 practice attacks plus six normal questions, giving 72 requests across both models and versions. Option 8 runs this comparison through `evaluation.attack_practice`. It saves a new folder with `requests.jsonl` and `manifest.json`. Read [ATTACK_PRACTICE](../docs/ATTACK_PRACTICE.md) before marking results.
