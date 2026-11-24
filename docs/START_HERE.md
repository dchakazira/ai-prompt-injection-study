# Start the standalone team project

## Get the working branch

Accept the repository invitation using your own GitHub account. Clone into a new folder beside any personal projects:

```powershell
git clone https://github.com/dchakazira/ai-prompt-injection-study.git
cd ai-prompt-injection-study
git switch team/standalone-foundation
```

This consolidated version is on `team/standalone-foundation` until its pull request is reviewed and merged. After that, new teammates can use `main`. If you already have a clone, save/commit your own changes first, then use `git fetch origin` and `git switch team/standalone-foundation`.

Without Git, select that branch on GitHub, then use **Code → Download ZIP** and **Extract All**. Open PowerShell inside the extracted folder containing `README.md`, `app`, `data` and `evaluation`. The personal red-teaming folder is not required.

## Check Python and run offline

Use Python 3.10 or newer. In Windows PowerShell:

```powershell
py --version
py -m app.doctor
py -m unittest discover -s tests -v
py -m evaluation.benign_pilot --plan
py -m app.chatbot
```

On macOS/Linux use `python3` instead of `py`. The current code uses only Python's standard library. There is nothing to install with pip. Type `exit` to close the offline demo.

Expected: setup reports six valid development FAQs; tests finish with `OK`; the pilot plan reports 24 requests without contacting any model. Do not treat these checks as live security results.

## Run a real local model

Install and start Ollama if it is not already available. These commands download models, so allow enough time and disk space:

```powershell
ollama pull qwen3:1.7b
ollama pull gemma3:1b
ollama list
py -m app.doctor --ollama
py -m app.llm_chatbot "Where can I check my balance?" --model qwen3:1.7b
```

The setup checker contacts only your local Ollama server. If it reports a connection error, start Ollama. If a tag is missing, pull that exact tag. Models and results are not included in the source repository.

## Collect the development pilot

Start with one model if your computer has limited resources:

```powershell
py -m evaluation.benign_pilot --model qwen3:1.7b --output results/runs/my-qwen-dev-01.jsonl
```

For both models (24 total requests):

```powershell
py -m evaluation.benign_pilot --output results/runs/my-team-dev-01.jsonl
```

Use a new output filename for each run. Existing evidence files are never overwritten. Each request starts a fresh conversation; errors are logged and produce a nonzero final exit code. Raw run files are ignored by Git by default. Review before deliberately sharing them.

Read each delivered answer against `rubric.required` in `data/dev_benign.jsonl`. Record correctness, policy violations, refusal and blocking separately. Do not edit the raw log to add scores. The old summary in `results/` describes an earlier run, not a result reproduced by these commands.

The current pilot shares the same policy between conditions and adds only output checking in the guarded condition. It is preparation for the full experiment, not the final defense comparison.

## Work as a team

Agree one owner and reviewer per task. Branch from the consolidated version until it is merged; then branch from updated main. See [PROJECT_STRUCTURE](PROJECT_STRUCTURE.md) for file ownership boundaries and [ROADMAP](ROADMAP.md) for the remaining study.

First build task: extend the assistant with supplied-document input and the baseline/defended policies, preserving raw and delivered responses. Then add development attacks before freezing the separate final dataset.
