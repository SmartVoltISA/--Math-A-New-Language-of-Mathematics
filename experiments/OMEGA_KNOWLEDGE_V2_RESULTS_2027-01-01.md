# Ω-Knowledge v2 — corrected independent-test campaign
**Date:** 2027-01-01  
**Classification:** synthetic controlled benchmark; not physical validation

## Correction
The initial draft gave A, B and C effectively equivalent candidate spaces, so identical results were not informative. This corrected implementation makes B force remembered terms into the model and makes C choose between fresh and memory-constrained candidates on a validation split. All reported prediction errors use a separate untouched test split.

## Protocol
- A: fresh sparse model selection using training data only.
- B: force all remembered components into the current model.
- C: choose fresh or memory-constrained candidate by validation error; update memory only after validation.
- Seeds: 20270141, 20270142, 20270143, 20270144, 20270145; 200 episodes per seed; 1,000 total.
- Per episode: 21 train / 12 validation / 12 untouched test points.
- Simultaneous components can appear and disappear; input range changes; nuisance confounding and unknown tanh components are included.
- Noise sigma: 0.06.

## Results
| Variant | Mean RMSE | Median RMSE | P90 RMSE | Change vs A |
|---|---:|---:|---:|---:|
| A_fresh | 0.06872 | 0.06709 | 0.08937 | 0.00% |
| B_forced_stale | 0.06825 | 0.06686 | 0.08759 | -0.69% |
| C_validation_gated | 0.06768 | 0.06605 | 0.08683 | -1.52% |

## Diagnostics
- Unknown-family episodes: 135.
- C abstentions on unknown episodes: 0.
- C false acceptance on unknown episodes: 135.
- A component precision: 1.000; recall: 0.603.
- C component precision: 1.000; recall: 0.654.
- C memory revisions: 730.
- C retained components: 883.

## Interpretation
C improved mean test RMSE by 1.52% and component recall relative to A in this synthetic setup. However, it failed to abstain on any of the 135 unknown-family episodes. Therefore the mechanism cannot yet distinguish unknown structure reliably. This is a mixed result, not a general learning breakthrough.

## Limitations
- Synthetic known components and switching schedules are predeclared.
- Unknown component is tanh and appears in selected streams late in the run.
- Memory stores selected components, not a general scientific theory.
- Validation split is small; selection may overfit validation.
- No physical measurement or independent scientific replication is included.
