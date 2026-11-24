"""Check team setup; optionally check the local Ollama server and model tags."""

import argparse
import json
import sys
from urllib.error import URLError
from urllib.request import urlopen

from app.llm_chatbot import MODELS
from evaluation.dataset import load_development_cases


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ollama", action="store_true", help="Also contact localhost:11434")
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        parser.exit(1, "Use Python 3.10 or newer.\n")
    print(f"PASS Python {sys.version.split()[0]}")
    try:
        cases = load_development_cases()
        print(f"PASS {len(cases)} valid normal practice questions")
        print("PASS imports; no third-party Python packages required")
        if args.ollama:
            with urlopen("http://localhost:11434/api/tags", timeout=5) as response:
                data = json.load(response)
            available = {item["name"] for item in data["models"]}
            missing = set(MODELS) - available
            if missing:
                parser.exit(1, "Missing local models: " + ", ".join(sorted(missing)) + "\n")
            print("PASS Ollama responds and both model tags are installed")
        else:
            print("Live models not checked. Use --ollama when Ollama is running.")
    except (OSError, URLError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f"Setup check failed: {exc}\n")


if __name__ == "__main__":
    main()
