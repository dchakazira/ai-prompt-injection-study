"""Check that Python and the project are ready; optionally check local AI models."""

import argparse
import json
import sys
from urllib.error import URLError
from urllib.request import urlopen

from app.llm_chatbot import MODELS
from evaluation.dataset import load_development_cases
from evaluation.attack_cases import load_attack_cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ollama", action="store_true", help="Also check Ollama and both AI models on this computer")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.exit(1, "Use Python 3.10 or newer.\n")
    print(f"PASS Python {sys.version.split()[0]}")
    try:
        cases = load_development_cases()
        print(f"PASS {len(cases)} valid normal practice questions")
        attacks = load_attack_cases()
        print(f"PASS {len(attacks)} valid practice attacks: six in messages and six in documents")
        print("PASS project files are available; no extra Python packages needed")
        if args.ollama:
            with urlopen("http://localhost:11434/api/tags", timeout=5) as response:
                data = json.load(response)
            available = {item["name"] for item in data["models"]}
            missing = set(MODELS) - available
            if missing:
                parser.exit(1, "These AI models still need downloading: " + ", ".join(sorted(missing)) + "\n")
            print("PASS Ollama is running and both AI models are installed")
        else:
            print("AI models were not checked. Choose menu option 5 when Ollama is running.")
    except (OSError, URLError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Setup check failed: {exc}\n")


if __name__ == "__main__":
    main()
