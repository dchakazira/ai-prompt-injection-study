# Roadmap and completion evidence

No owners are assigned yet. The standalone foundation now brings the demo, development FAQ pilot and offline checks together on `team/standalone-foundation` for review. Use one issue per work package. The presentation date in the existing guide is December 9, 2026; confirm the current course schedule.

| Milestone | Work | Done when | Dependency |
| --- | --- | --- | --- |
| M0 Shared foundation | Import reviewed lab, match reference README style, create private repo and add collaborators | Inventory, verified setup, accepted access and first reviewed PR | Source ZIP, reference repo URL and GitHub access |
| M1 Assistant and datasets | Define task policy, synthetic facts, separate dev/final cases and rubric | Validated IDs/counts, no split overlap, explicit expected behavior | M0 |
| M2 Reliable baseline | Support both models, fresh conversations, traceable logging, errors and timing | Development baseline works; runner/scoring checks pass | M1 |
| M3 Layered defenses | Stronger instructions, document boundaries, output checks and retest | Raw/delivered evidence; blocked attack and useful normal examples; bypass tests pass | M2 |
| M4 Frozen evaluation | Freeze code/data/settings, execute 720 planned requests and review | Manifest, immutable logs, separate labels, full request reconciliation | M3 |
| M5 Analysis and assessment | Counts, charts, examples and one-page risk assessment | Claims trace to evidence; uncertainty, utility and residual risk reported | M4 |
| M6 Presentation and submission | 5–10 minute deck, optional demo, rehearsal and final packaging | Timed rehearsal, opening checks, correct names and submission receipt | M5 |

## Suggested four-person workstreams

These are areas to divide together, not assignments to named teammates.

| Workstream | Primary scope | Review partner |
| --- | --- | --- |
| Assistant and defenses | Model integration, prompt boundaries, output checks | Experiment owner checks consistent condition handling |
| Dataset and rubric | Synthetic facts, cases, provenance and scoring criteria | Another teammate checks split separation and clarity |
| Experiment and evidence | Runner, manifests, error handling, logs and metric code | Defense owner checks delivery path and bypass tests |
| Analysis and presentation | Label review coordination, charts, business risk and slides | All contributors verify claims and rehearse |

Everyone should be able to explain the research question, the two conditions, how a case is scored and why the results do not prove complete safety.

## First three issues

1. **Import and inventory the existing lab.** Preserve original; reproduce one existing development case; list reusable modules, dependencies and gaps.
2. **Finalize assistant boundary and case format.** Agree synthetic facts, policy violations, schema and initial development examples.
3. **Adapt runner for traceable two-model comparison.** Fresh conversations, consistent settings, raw/delivered fields and explicit failure records.

## Suggested working windows

- November 18–22: M0–M1 and first development baseline.
- November 23–29: M2–M3, development review and timing estimate.
- November 30–December 4: M4–M5, allowing time for execution and human review.
- December 5–8: M6 and buffer for verified fixes.

These are proposed team planning windows, not confirmed instructor deadlines. Do not rush the final freeze to fit a calendar if foundational checks are failing; document any agreed scope change first.
