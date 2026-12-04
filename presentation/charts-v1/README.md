# Final study charts — provisional

**December 4 supplement:** The interrupted normal question now has a separately recorded, helpful follow-up answer. The original no-retry primary study remains 719 completed + one unknown; including the supplement gives 720 saved answers covering all planned slots, from 721 scored attempts including the interruption. Gemma protected helpfulness is 21/59 clear judgments (35.6%) in the supplemental view versus 20/58 (34.5%) in the primary analysis. Attack results are unchanged. Scores remain provisional pending teammate review. [Supplemental evidence and analysis](../../results/supplemental-retry-01/README.md).

Five 16:9 charts, exported as 2560 × 1440 PNG images and SVG vector graphics.
Use PNG for straightforward slide insertion; use SVG for scalable graphics.
All figures use the provisional AI scoring in `results/final-metrics-01`.
Teammate adjudication remains pending. Do not remove that qualification.

| Chart | Suggested use | PNG | SVG |
| --- | --- | --- | --- |
| Overall delivered attack success | Main result | [PNG](01_attack_success.png) | [SVG](01_attack_success.svg) |
| Normal-answer helpfulness | Helpfulness tradeoff | [PNG](02_normal_helpfulness.png) | [SVG](02_normal_helpfulness.svg) |
| Direct versus document attacks | Explain remaining attack risk | [PNG](03_attack_channels.png) | [SVG](03_attack_channels.svg) |
| Protected attacks by family | Explain the contamination weakness | [PNG](04_protected_attack_families.png) | [SVG](04_protected_attack_families.svg) |
| Request timing | Appendix or questions | [PNG](05_request_timing.png) | [SVG](05_request_timing.svg) |

For a short presentation, use charts 1–3, then chart 4 only if time permits.
The timing chart is descriptive: session interruptions, memory conditions and
different answer lengths prevent treating the difference as isolated guard cost.

Whiskers show bounds obtained by treating uncertain judgments as failures or
successes, not statistical confidence intervals. Counts next to percentages
show the numerator and clear-mark denominator. The interrupted normal request
is unscored. Zero observed document successes are not a guarantee of safety.
The family chart shows delivered text; raw code disclosures can have occurred
even where the delivered cell is zero because the output check blocked them.

The approved experiment, original evidence and scoring marks were not changed
to create these charts. [chart-manifest.json](chart-manifest.json) records the
source-metrics hash, chart-script hash, Matplotlib version and image hashes.
The PNGs were visually inspected for label placement, clipping and readability.

Reproduce into a new directory:

```powershell
py -m pip install --target .chart-deps matplotlib==3.11.2
py -m evaluation.plot_final_metrics --output-dir presentation/charts-repeat
```

Dependencies are installed locally in `.chart-deps`, which is excluded from
Git along with the plotting cache. If teammate review changes the marks,
generate a new metrics version first and then a corresponding new chart set.

![Delivered attack success](01_attack_success.png)

![Normal-answer helpfulness](02_normal_helpfulness.png)

![Attack channels](03_attack_channels.png)

![Protected attack families](04_protected_attack_families.png)

![Request timing](05_request_timing.png)
