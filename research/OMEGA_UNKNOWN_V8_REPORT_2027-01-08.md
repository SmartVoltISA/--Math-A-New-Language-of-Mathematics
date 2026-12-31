# Ω-UNKNOWN v8 — 2027-01-08

## Status
**SYNTHETIC_PARTIAL_TEST / NOT PROVEN.**

## Research question
Can the detector distinguish no interaction, detected interaction, and insufficient evidence while the interaction appears and disappears over time?

## Design
- Three correlation levels: 0.0, 0.8, 0.95.
- Window sizes: 40, 80, 160 observations.
- Four interaction families: product, local bump, threshold, oscillatory.
- Two amplitudes: 0.18 and 0.32; Gaussian noise SD 0.10.
- Calibration: 1,620 additive-only windows, with thresholds stratified by correlation and sample size.
- Stationary test: 4,320 windows (3,240 with interactions and 1,080 additive-only controls).
- Temporal test: 2,160 episodes × 3 windows = 6,480 windows. Interaction patterns alternate between none→active→none and active→none→active.
- Detection uses an additive basis and a residualized 2-D RBF interaction dictionary; score is held-out relative MSE reduction.
- Decision states: NO_RELATION, RELATION, INSUFFICIENT. Abstention is triggered for N<80, fewer than 7 occupied cells in a 4×4 support grid, or absolute observed correlation above 0.985.

## Main results
- Relation recall among all interaction windows: **18.12%**.
- Missed interaction windows: **48.55%**.
- Interaction windows classified as insufficient: **33.33%**.
- False positive rate on additive-only controls: **1.30%**.
- Additive-only controls abstained: **33.33%**.
- Temporal window state accuracy: **43.87%**.
- Temporal abstention rate: **33.33%**.

## Dependence on sample size
| N | Relation recall | False positive rate | Abstention on relation |
|---:|---:|---:|---:|
| 40 | 0.00% | 0.00% | 100.00% |
| 80 | 19.26% | 2.22% | 0.00% |
| 160 | 35.09% | 1.67% | 0.00% |

## Dependence on correlation
| Correlation | Relation recall | False positive rate |
|---:|---:|---:|
| 0.0 | 26.02% | 0.83% |
| 0.8 | 19.44% | 1.94% |
| 0.95 | 8.89% | 1.11% |

## Interpretation
The three-state output is operationally implemented, but the experiment exposes a major trade-off. At N=40 the detector abstains on every window by design. At N=80 and N=160 it returns decisions, but recall remains low (19.26% and 35.09%). False positives stay around 1–2%, but this is not enough to call the detector useful as a general-purpose mechanism finder.

Temporal state accuracy is 43.87%, so the current approach does not reliably track appearance and disappearance of interactions. The abstention rule is conservative, but it is not yet calibrated as a principled statistical confidence interval; it is a predeclared support heuristic.

## Decision
**NOT PROVEN.** v8 demonstrates a working three-state decision pipeline and exposes its failure modes. It does not demonstrate reliable temporal tracking. Do not claim general unknown-relation detection.

## Next experiment
Use sequential change-point detection on the interaction score, evaluate delayed detection and false alarms per episode, and replace the hand-set abstention rule with calibration based on coverage/support and uncertainty. Add an explicit held-out interaction family and test on real measurements when available.