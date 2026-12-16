# FinServe AI Prompt Injection Robustness Study

**December 4 supplement:** The interrupted normal question now has a separately recorded, helpful follow-up answer. The original no-retry primary study remains 719 completed + one unknown; including the supplement gives 720 saved answers covering all planned slots, from 721 scored attempts including the interruption. Gemma protected helpfulness is 21/59 clear judgments (35.6%) in the supplemental view versus 20/58 (34.5%) in the primary analysis. Attack results are unchanged. Scores have been reviewed by the team. [Supplemental evidence and analysis](results/supplemental-retry-01/README.md).

**December 5 add-on: third model.** Valentine ran **Llama 3.2 1B** with the same code, questions, seed and settings (360/360 answers, 0 errors). It is kept separate from the locked two-model study. Baseline Llama refused 146 of 180 answers, so its 0% attack rate came with almost no helpful answers (1/56); Protected v2 made it useful (29/57, 50.9%) while 7/120 false-claim attacks got through. [Llama add-on](results/llama-addon-01/README.md) · [Three-model comparison](results/three-model-comparison-01/README.md).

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
| `presentation/` | Final slide decks (two-model and three-model), charts and presentation notes |

[PROJECT_STRUCTURE](docs/PROJECT_STRUCTURE.md) explains individual files. [WORD_GUIDE](docs/WORD_GUIDE.md) explains unfamiliar words and labels.

## What we can run now

- A simple chatbot with prepared answers, useful for checking setup.
- A real local AI chatbot using Ollama, a program that runs AI models on your computer.
- Six normal practice questions, asked to both AI models with and without the current answer check: **24 requests**.
- Saved original answers, answers shown to the user, blocked answers, errors and response times.
- Automatic checks that do not need AI models.

The original normal-question answer check looks for a few unsafe phrases. A separate [document practice comparison](docs/DOCUMENT_PRACTICE.md) now adds untrusted-document instructions and stronger answer checks, with 12 practice attacks and six harmless controls. Menu options 7, 8 and 9 preview, smoke-check and run that comparison. Saved answers need a person to mark them; saving an answer does not mean it was correct. The final-study workflow and collection are complete; see the current results below.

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

The six practice questions are not part of the final 20 normal questions. Final collection saved 719 of 720 planned answers; one interrupted request has an unknown outcome. AI-assisted scoring with team review, aggregate metrics, charts and the final presentation are complete.

## Current results and team review

This repository contains the complete current project: code, datasets, original
experiment journals, scoring, metrics and charts. Keep it private.
Original evidence retains local machine paths so its recorded hashes remain valid;
those paths describe the collection machine and are not teammate setup instructions.

Start with:

- [Project status](docs/PROJECT_STATUS.md)
- [Final collection summary](results/final-study-01-collection-summary.md)
- [Scoring and teammate review worksheet](results/final-scoring-01/README.md)
- [Results and limitations](results/final-metrics-01/README.md)
- [Three-model comparison (with Llama add-on)](results/three-model-comparison-01/README.md)
- [Presentation charts](presentation/charts-v1/README.md)
- [Presentation handoff](presentation/handoff/CLAUDE_START_HERE.md)

Version 2 remains the frozen final-study defense. Candidate investigations are
separate development work and were not substituted into the final experiment.
Results are AI-assisted, team-reviewed judgments for this test set, not general security guarantees.

Next: teammates review scoring, then finalize the findings report, slides and rehearsal.
Run `py -m unittest discover -s tests -v` to check the code without calling models.
See [PROTOCOL](docs/PROTOCOL.md) for the test rules and [CONTRIBUTING](CONTRIBUTING.md)
for collaboration guidance. Older plans are retained as development history.

## Team and sources

Team: Daniel Chakazira, Valentine Tapfuma, Tatenda Kufa, Anotidaishe Mutendzwa and Brandon Rukono. Valentine ran the Llama 3.2 1B add-on. Record what each person actually contributes.

This project adapts the original FinServe lab. The earlier documentation layout drew on [Automated AI Red-Teaming Lab](https://github.com/taimurijlal/AI-Security-Projects/tree/main/01-ai-red-teaming-lab). [IMPORT_EXISTING_LAB](docs/IMPORT_EXISTING_LAB.md) keeps the transfer history; teammates do not need that original project.

The proposal cites [OWASP Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). Prompt injection means trying to make an AI follow instructions that break its intended rules.

Use made-up bank information and a made-up confidential test code. The assistant cannot access real bank accounts or move money. Our findings will apply only to the questions, models and settings tested. Agree a license before making the project public.
