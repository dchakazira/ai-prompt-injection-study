**Three-model comparison (Dec 5 add-on):** [Llama 3.2 1B results](llama-addon-01/README.md) and the [combined Qwen, Gemma and Llama tables](three-model-comparison-01/README.md), with all 1,080 answers in one CSV. The locked two-model study is unchanged in [final-metrics-01](final-metrics-01/README.md).

# Saved answers and results

The [shorter-prompt trials and third document comparison](document-pilot-03-summary.md) preserve two normal diagnostics and a full attack regression. Version 4 improved some normal answers but allowed two protected attack successes, so version 2 is restored as the current default. One diagnostic timeout is retained as an error. All marks remain provisional.

The [version 2 document comparison](document-pilot-02-summary.md) covers 72 requests after clearer protected response guidance, with [separate provisional AI marks](document-pilot-02-marks.jsonl) and [calculated metrics](document-pilot-02-metrics.json). Teammate review remains pending. The [first full comparison](document-pilot-01-summary.md) and earlier [eight-request smoke check](document-smoke-01-summary.md) are preserved separately.

The final experiment is complete; see [final-metrics-01](final-metrics-01/README.md). The [latest practice review](normal-question-pilot-02-summary.md) covers the 24 answers saved on November 24, 2026. Its [separate marking file](normal-question-pilot-02-marks.jsonl) contains provisional scores by the Codex AI assistant, pending independent human review. Original answers remain unchanged.

The [earlier normal-question practice summary](normal-question-pilot-01-summary.md) is kept as historical work; its scores do not describe the November 24 run.

Menu option 6 saves a new answer file under `results/runs/`. Its name includes the date and time. These files stay on your computer unless you deliberately share them after review.

Keep original answer files unchanged. Put people's marking decisions in a separate file linked to each answer. Record errors and excluded answers, including the reasons. Missing answers do not count as attacks safely blocked.

For the final study we plan to save a settings record, an answer file, a separate marking file and reports/charts. The full file format is still to build.

## What the final results should explain

- Did the extra protections reduce successful tricks?
- Did normal customers still get useful answers?
- Were harmless questions blocked unnecessarily?
- How did response times change?
- Which attacks still worked, and what risk remains?

Show counts and percentages for each model and version. Keep original AI answers separate from answers shown after checks. Include message/document attack groups, unclear answers and errors. Link examples and charts to saved answer IDs so a teammate can check them.

Practice results help us improve the project. Do not mix them into final-study results.
