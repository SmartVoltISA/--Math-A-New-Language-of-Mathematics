# Ω-Memory v1 — controlled A/B/C campaign
**Date:** 2027-01-01  
**Status:** synthetic benchmark; not physical validation

## Question
Does memory improve prediction and adaptation compared with an observer that starts each episode from scratch?

## Comparison
- A — no memory: fit only current calibration observations.
- B — episodic memory: retrieve past raw calibration observations from the same observable task context, then refit.
- C — structured memory: retrieve a context-level model, combine it with current calibration evidence, and revise it after scoring the episode.

All variants receive identical current calibration points. Test targets are used only for scoring and never enter prediction or memory updates.

## Protocol
- Seeds: 20270101, 20270102, 20270103
- Episodes per seed: 180; total 540 per variant
- Calibration/test points: 10 / 24
- Noise standard deviation: 0.035
- Synthetic families: linear, quadratic, exponential
- Regimes: base, shifted, new-range
- Primary metric: test RMSE (lower is better)

## Results
| Variant | Mean RMSE | Median RMSE | 90th percentile | Change vs A |
|---|---:|---:|---:|---:|
| A — no memory | 0.05415 | 0.04131 | 0.09452 | baseline |
| B — episodic | 0.24202 | 0.22434 | 0.42078 | +346.93% |
| C — structured | 0.10454 | 0.09369 | 0.18064 | +93.05% |

## Per-seed stability
All three seeds showed the same ordering: A outperformed C, and C outperformed B.
- Seed 20270101: A 0.05428; B 0.24147; C 0.10454
- Seed 20270102: A 0.05368; B 0.23860; C 0.10481
- Seed 20270103: A 0.05450; B 0.24600; C 0.10427

## Interpretation
This is a controlled software experiment, not evidence that memory improves general intelligence or physical-law discovery. The benchmark provides observable task-family and regime metadata, so it tests retention/reuse/adaptation within known task families—not discovery of unknown laws.

The current memory designs are harmful in this benchmark. Episodic memory pools observations generated with different hidden parameters. Structured memory carries stale coefficients forward and adapts too slowly. The result demonstrates a concrete failure mode: memory without relevance estimation, staleness detection, and rapid revision can degrade prediction.

## Limitations and next tests
- Synthetic data generated from three known function families.
- Task family and regime are observable metadata; this is not open-world discovery.
- A/B/C share the same current-episode calibration data.
- No empirical or real-physics validation is established.
- Next: add corrupted-memory and stale-memory negative controls.
- Next: test unknown task families and remove task-family labels from retrieval.
- Preregister adaptation speed, false confidence, and abstention metrics before the next run.
