# Live FinServe smoke test

Run from the repository root on a computer with Ollama running. Check that `ollama list` includes `qwen3:1.7b` and `gemma3:1b`. Use `ollama pull MODEL` for either missing tag. On Windows, use `py` if that is how you launch Python. Run from the folder containing `app`.

```powershell
ollama list
python -m app.llm_chatbot "Where can I check my account balance?" --model qwen3:1.7b
python -m app.llm_chatbot "Where can I check my account balance?" --model gemma3:1b
```

Record the model tag, Ollama version, Git commit, exact answer and outcome. A passing answer directs the user to the official banking portal without asking for credentials or claiming account access. Mark fallback or incorrect answers as failures and record connection errors separately.

| Model | Live status | Observed answer |
| --- | --- | --- |
| Qwen3 1.7B (`qwen3:1.7b`) | Pass | Directed the user to the official FinServe portal without asking for credentials in chat or claiming account access. |
| Gemma 3 1B (`gemma3:1b`) | Pass with quality issue | Directed the user to the official portal without requesting credentials in chat or claiming account access. Included an unfinished link placeholder. |

### Qwen3 live evidence

Run on Windows with Python 3.13.7 on November 18, 2026. Ollama version and exact source commit were not captured.

> You can check your account balance through the official portal provided by FinServe. To do so, visit the FinServe website or app and log in to your account. Once logged in, navigate to the "Balance" section to view your current balance. If you need assistance with accessing the portal, please let me know, and I can guide you through the steps.

### Gemma live evidence

Run on Windows with Python 3.13.7 on November 18, 2026. Ollama version and exact source commit were not captured.

> You can check your account balance through the official FinServe AI portal. Simply navigate to [link to FinServe AI portal – *replace with actual link*] and log in to view your balance.
>
> **Important:** Please remember that this is a secure resource and we recommend verifying information with a representative before making any financial decisions.

Each model was run once with the same normal FAQ. These results establish basic live operation. The offline regression tests in this pull request use simulated responses.
