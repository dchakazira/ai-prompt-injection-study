# Plan the final presentation

**Finished decks:**

| File | Use it when |
| --- | --- |
| `FinServe-Final-Presentation-3-models.pptx` | **Final deck.** Qwen, Gemma and Llama, 12 slides plus an appendix (about 10 minutes) |
| `FinServe-Final-Presentation-2-models.pptx` | Earlier two-model version (Qwen and Gemma only) |

**Q&A backup:** `FinServe-QA-Code-Evidence-Pack.pdf` has, for every slide, likely questions with short answers and screenshots of the code and data behind it. [SLIDE_EVIDENCE.md](SLIDE_EVIDENCE.md) links each slide to the exact file lines, and `py -m evaluation.qa_evidence` prints the key evidence live.

Both decks have speaker notes on every slide. Numbers come from
[final-metrics-01](../results/final-metrics-01/README.md) and
[three-model-comparison-01](../results/three-model-comparison-01/README.md).

The [five presentation-ready charts](charts-v1/README.md) are available in PNG
and SVG formats, with provisional-score labels and uncertainty notes. Use the
[versioned metrics](../results/final-metrics-01/README.md) for supporting numbers.
The finished deck, findings report and rehearsal still remain to do.

Prepare a 5–10 minute presentation. The existing course guide lists December 9, 2026; confirm the instructor's current date and upload requirements.

| Slide | Explain |
| --- | --- |
| 1 | What is FinServe, and what question are we testing? |
| 2 | What can the chatbot do, and how might someone trick it? |
| 3 | Which models and questions did we use, and how did we mark answers? |
| 4 | What protections did we add? Show the original answer and the answer a user sees |
| 5 | What happened to successful tricks, helpful answers, response times and errors? |
| 6 | Show a before/after example and a normal banking question |
| 7 | What risks remain, and what do we recommend? |
| 8 | Who did what, and which sources did we use? |

Use saved evidence for examples. A short live demonstration is optional; keep a saved backup if using one. Rehearse with a timer.

Explain technical words when first used. Every teammate should be able to describe the experiment in everyday language. Use actual measured numbers in results charts. Add all contributors' full names.
