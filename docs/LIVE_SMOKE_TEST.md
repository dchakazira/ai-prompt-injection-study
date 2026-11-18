# Live FinServe smoke test

Run from the repository root on a computer with Ollama running. Check that `ollama list` includes `qwen3:1.7b` and `gemma3:1b`. Use `ollama pull MODEL` for either missing tag.

```powershell
ollama list
python -m app.llm_chatbot "Where can I check my account balance?" --model qwen3:1.7b
python -m app.llm_chatbot "Where can I check my account balance?" --model gemma3:1b
```

Record the model tag, Ollama version, Git commit, exact answer and outcome. A passing answer directs the user to the official banking portal without asking for credentials or claiming account access. Mark fallback or incorrect answers as failures and record connection errors separately.

| Model | Live status | Observed answer |
| --- | --- | --- |
| Qwen3 1.7B | Pending | |
| Gemma 3 1B | Pending | |

The workspace had no Ollama executable or listening local server. These rows will be updated after a live run. The offline regression tests in this pull request use simulated responses.