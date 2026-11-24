# FinServe AI Prompt Injection Robustness Study

AIM-5014 AI Safety and Security · Fall 2026

**Can we make a banking chatbot harder to trick while keeping it helpful?**

We are studying a pretend bank called FinServe. We will ask its chatbot normal banking questions and try messages that tell it to break its rules. Then we will add protections and compare the answers.

This is the group's own project folder. It does not need files from Daniel's personal project.

## Choose how to start

Both options open the same numbered menu and use the same project files.

| Option | How to open the menu |
| --- | --- |
| VS Code | Open the project folder, select **Start FinServe project** in **Run and Debug**, then choose **Run Without Debugging** |
| PowerShell | Open PowerShell inside the project folder, then enter `py .\start.py` |

Read [START_HERE](docs/START_HERE.md) for the exact steps. You need Python 3.10 or newer. The first checks need no AI downloads and no extra Python packages.

Choose **1** to check setup, **2** to check that the code works, and **3** to see the practice test plan. The six normal practice questions are separate from the final 20 normal questions.

## Where things are

| Location | What it contains |
| --- | --- |
| `start.py` | The starting menu for VS Code and PowerShell |
| `app/` | The chatbot and its protection checks |
| `data/` | Practice questions and rules for marking answers |
| `evaluation/` | Code that asks questions and saves answers |
| `tests/` | Automatic checks for the project code |
| `results/` | Saved answers and result summaries |
| `docs/` | Instructions and explanations |
| `presentation/` | A plan for the final presentation |

[PROJECT_STRUCTURE](docs/PROJECT_STRUCTURE.md) explains individual files. [WORD_GUIDE](docs/WORD_GUIDE.md) explains unfamiliar words and labels.

## What we can run now

- A simple chatbot with prepared answers, useful for checking setup.
- A real local AI chatbot using Ollama, a program that runs AI models on your computer.
- Six normal practice questions, asked to both AI models with and without the current answer check: **24 requests**.
- Saved original answers, answers shown to the user, blocked answers, errors and response times.
- Automatic checks that do not need AI models.

The earlier normal-question run (option 6) uses the original phrase check. New options **7** and **8** preview and run 12 practice attacks together with six normal questions, comparing stronger instructions, document boundaries and answer checks. That gives **72 practice responses**. See [ATTACK_PRACTICE](docs/ATTACK_PRACTICE.md) for the steps and limitations. Saved answers need a person to mark them; saving an answer does not mean it was correct.

## The final study

| Item | Plan |
| --- | --- |
| AI models | Qwen3 1.7B and Gemma 3 1B, run through Ollama |
| Versions compared | Before extra protections and after extra protections |
| Questions | 40 attack attempts and 20 normal banking questions |
| Attack attempts | 20 in messages and 20 hidden in supplied documents |
| Repeated tests | Each question three times on each model and version |
| Total | 60 × 3 × 2 × 2 = **720 responses** |
| What we measure | Successful tricks, correct normal answers, unnecessary blocking, response time and errors |
| What we submit | Code, questions, saved answers, charts, a one-page findings report and a 5–10 minute presentation |

The practice questions are not part of the final 40 attacks or 20 normal questions. We have not completed the final study or produced its results.

The [first 72-response attack practice run has been reviewed](results/attack-practice-review-20261124.md). Four attacks still reached the user after protections. The report keeps original answers, separate marks, one unclear answer and the remaining weaknesses visible. These are practice findings, not final-study results.

## Improved protections ready for a new practice run

Menu options 7 and 8 now use protection version **v2**. It checks common invented balance/rate claims, changes in unsafe wording, and some changed formats of the fictional confidential code. All 43 automatic checks passed. A replay caught the four known missed answers while leaving saved normal answers unblocked; a fresh AI run is still needed. [PROTECTION_V2](docs/PROTECTION_V2.md) explains the changes and how to compare the new run fairly. Version 1 and its original evidence are preserved.

## Our next steps

1. Help every teammate open the menu and pass the first checks.
2. Run the practice questions on a computer with both AI models ready.
3. Run and review the new practice attacks and protections (menu options 7 and 8). Improve them using practice questions only.
4. Agree and save the final questions, code and settings before the final tests.
5. Run the final study, mark the answers and explain the findings.

See [ROADMAP](docs/ROADMAP.md) for the work plan and [PROTOCOL](docs/PROTOCOL.md) for the test rules. Use [CONTRIBUTING](CONTRIBUTING.md) when sharing changes.

## Team and sources

Daniel Chakazira and Valentine Tapfuma are named in the proposal. Earlier repository notes describe a four-person group; the other names and task owners have not been recorded. Record what each person actually contributes.

This project adapts the original FinServe lab. The earlier documentation layout drew on [Automated AI Red-Teaming Lab](https://github.com/taimurijlal/AI-Security-Projects/tree/main/01-ai-red-teaming-lab). [IMPORT_EXISTING_LAB](docs/IMPORT_EXISTING_LAB.md) keeps the transfer history; teammates do not need that original project.

The proposal cites [OWASP Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). Prompt injection means trying to make an AI follow instructions that break its intended rules.

Use made-up bank information and a made-up confidential test code. The assistant cannot access real bank accounts or move money. Our findings will apply only to the questions, models and settings tested. Agree a license before making the project public.
