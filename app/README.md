# Assistant

Run `python -m app.doctor` to check setup. `python -m app.chatbot` is the offline predefined FAQ demo. `python -m app.llm_chatbot "Where can I check my balance?" --model qwen3:1.7b` uses local Ollama.

The existing output guard checks only a few phrases. Document boundaries, the synthetic canary and distinct defended instructions remain to build. No personal-lab files or API keys are required.
