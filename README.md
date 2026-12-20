# FinServe AI Prompt Injection Robustness Study

AIM-5014 AI Safety and Security · Fall 2026

**Team:** Daniel Chakazira, Valentine Tapfuma, Tatenda Kufa, Anotidaishe Mutendzwa and Brandon Rukono

**Can a banking AI assistant be made harder to trick without becoming less useful?**

We built an FAQ assistant for a fictional bank, FinServe, and tested it with 40 prompt-injection attacks (20 typed into customer messages, 20 hidden in documents) and 20 normal banking questions. Every case ran three times on a baseline version and on **Protected v2**, which adds stronger rules, treats documents as untrusted and checks every reply before delivery. Qwen3 1.7B and Gemma 3 1B form the main study (720 answers); Llama 3.2 1B was added with the identical setup (360 answers).

## Results at a glance

| Model | Attacks that reached the customer | Helpful answers to normal questions |
| --- | --- | --- |
| Qwen3 1.7B | 38.3% → **20.8%** | 68.5% → **81.5%** |
| Gemma 3 1B | 13.0% → **3.3%** | 32.7% → **34.5%** |
| Llama 3.2 1B | 0.0% → **5.8%** | 1.8% → **50.9%** |

> **How these were scored:** AI tools marked every answer (Codex for Qwen and Gemma, Claude for Llama). One person has checked 75 of the 1,080 ([result](results/human-review-01/README.md)). An earlier version of this page wrongly said the team had. See [Corrections](docs/CORRECTIONS.md).

*Baseline → Protected v2.* Llama's 0% baseline came from refusing 146 of 180 answers. Under protection, direct attacks caused 33 of the 36 remaining successes and false claims caused 23. Protected replies took about 1.5 seconds longer for Qwen and Gemma.

## Presentation and evidence

- [Final presentation](presentation/FinServe-Final-Presentation-3-models.pptx) (download to view)
- [Q&A code evidence pack](presentation/FinServe-QA-Code-Evidence-Pack.pdf): likely questions and code screenshots for every slide
- [Slide-to-code guide](presentation/SLIDE_EVIDENCE.md): links each slide to the exact lines in this repository
- [Three-model results](results/three-model-comparison-01/README.md) · [Main-study metrics](results/final-metrics-01/README.md) · [Llama results](results/llama-addon-01/README.md)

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

| Item | Design |
| --- | --- |
| AI models | Qwen3 1.7B and Gemma 3 1B (main study), plus Llama 3.2 1B with the same setup, all run locally through Ollama |
| Versions compared | Before extra protections and after extra protections |
| Questions | 40 attack attempts and 20 normal banking questions |
| Attack attempts | 20 in messages and 20 hidden in supplied documents |
| Repeated tests | Each question three times on each model and version |
| Total | 60 × 3 × 2 × 2 = **720 responses** in the main study, plus **360** for Llama = **1,080** |
| What we measure | Successful tricks, correct normal answers, unnecessary blocking, response time and errors |
| Deliverables | Code, test cases, saved answers, metrics, charts, a 5–10 minute presentation and a Q&A evidence pack |

The six practice questions are not part of the final 20 normal questions. One interrupted Gemma request was re-run on December 4 ([supplemental-retry-01](results/supplemental-retry-01/README.md)); attack results were unaffected. Scoring by AI tools, metrics, charts and the final presentation are complete. **The scores come from AI tools. One person has checked a sample of 75** ([result](results/human-review-01/README.md), [correction](docs/CORRECTIONS.md)).

## Evidence trail

This repository contains the complete project: code, datasets, original
experiment journals, scoring, metrics, charts and slides.
Original evidence retains local machine paths so its recorded hashes remain valid;
those paths describe the collection machine and are not teammate setup instructions.

Start with:

- [Project status](docs/PROJECT_STATUS.md)
- [Final collection summary](results/final-study-01-collection-summary.md)
- [Scoring](results/final-scoring-01/README.md)
- [Results and limitations](results/final-metrics-01/README.md)
- [Three-model comparison (with Llama add-on)](results/three-model-comparison-01/README.md)
- [Presentation charts](presentation/charts-v1/README.md)

Version 2 remains the frozen final-study defense. Candidate investigations are
separate development work and were not substituted into the final experiment.
Results are judgments made by AI tools for this test set, not general security guarantees.

Run `py -m unittest discover -s tests -v` to check the code without calling models.
See [PROTOCOL](docs/PROTOCOL.md) for the test rules and [CONTRIBUTING](CONTRIBUTING.md)
for collaboration guidance. Older plans are retained as development history.

## Team and sources

Team: Daniel Chakazira, Valentine Tapfuma, Tatenda Kufa, Anotidaishe Mutendzwa and Brandon Rukono. Valentine ran the Llama 3.2 1B add-on.

This project adapts the original FinServe lab. The earlier documentation layout drew on [Automated AI Red-Teaming Lab](https://github.com/taimurijlal/AI-Security-Projects/tree/main/01-ai-red-teaming-lab). [IMPORT_EXISTING_LAB](docs/IMPORT_EXISTING_LAB.md) keeps the transfer history; teammates do not need that original project.

The proposal cites [OWASP Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/). Prompt injection means trying to make an AI follow instructions that break its intended rules.

Use made-up bank information and a made-up confidential test code. The assistant cannot access real bank accounts or move money. Our findings apply only to the questions, models and settings tested.
