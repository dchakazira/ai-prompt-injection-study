# Check that the code works

Open the starting menu in VS Code or PowerShell and choose **2**.

These automatic checks do not need Ollama or downloaded AI models. They check the simple chatbot, answer checking, saved errors, question files and preservation of existing answer records. They also check that the menu can start from outside the project folder.

Some checks use pretend model answers. Those temporary answers test the code and are not evidence about real AI performance.

For teammates working on code, the direct command is `python -m unittest discover -s tests -v`. The starting menu runs it from the correct folder.
