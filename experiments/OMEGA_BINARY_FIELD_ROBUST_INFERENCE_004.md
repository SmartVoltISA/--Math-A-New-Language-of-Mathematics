# Ω Binary Field Robust Inference 004 — Noise & Missing Data

**Status:** EXPERIMENTAL / EXECUTED / REPRODUCIBLE  
**Canonical status:** NOT CANONICAL  
**Date:** 2026-12-20

## Question

Can a binary-field learner infer useful transition structure when measurements are noisy and some cells are missing? Can it avoid selecting an unnecessarily complex interaction radius when two models predict almost equally well?

## Hidden process

- 1-D periodic binary field, 128 cells, 180 states per trajectory.
- Generator has radius 2 and fixed 32-bit elementary neighborhood rule 2533975088.
- The learner is not given the hidden radius or rule identifier.
- Each measured bit is independently missing with probability 10%, otherwise flipped with probability 0.5%.
- A training example is retained only if the target and every input bit for the candidate radius are observed.
- Candidate radii: 0, 1, 2, 3.
- Each candidate learns a lookup table by majority vote.
- Model selection uses validation only: choose the smallest radius within 0.1 percentage point absolute accuracy of the best validation score.
- Test evaluation compares predictions against the clean underlying next state, not the noisy target.

## Protocol

- Training: 30 independent trajectories, seeds 100–129.
- Validation: 10 independent trajectories, seeds 500–509.
- Test: 20 independent trajectories, seeds 1000–1019.
- Noise/missingness streams are deterministic and independent by seed and time.
- Baseline: persistence, predicting the center bit of the observed context unchanged.
- No data from test trajectories is used for fitting or model selection.

## Executed results

- Radius 0: validation **64.378%**, test **64.238%**, test examples **371,092**, persistence **55.488%**.
- Radius 1: validation **75.728%**, test **75.529%**, test examples **300,513**, persistence **55.428%**.
- Radius 2: validation **98.673%**, test **98.727%**, test examples **243,102**, persistence **55.447%**.
- Radius 3: validation **98.680%**, test **98.771%**, test examples **196,565**, persistence **55.413%**.
- Best validation score: **98.680%** (radius 3).
- Simplicity tolerance: **0.1 percentage point**.
- Eligible radii: **2 and 3**.
- Selected radius under the predeclared simplicity rule: **2**.
- Selected-model held-out clean-state accuracy: **98.727%**.
- Exact hidden 32-bit rule recovery: **NO** (measurement noise prevents exact table recovery).

## Interpretation

### Supported within this synthetic model

1. The inferred predictive structure remains useful despite 0.5% bit-flip noise and 10% missing measurements.
2. Candidate radii 0 and 1 underfit substantially; radius 2 is sufficient for near-perfect prediction.
3. Radius 3 scores only 0.044 percentage point higher on test than radius 2, despite using a larger context and fewer complete examples.
4. A predeclared simplicity preference selects radius 2 when the validation scores are practically tied.
5. The model reports uncertainty about exact rule recovery rather than claiming the hidden rule was recovered.

### Not established

1. The experiment does not show robust learning under high noise, adversarial missingness, or distribution shift.
2. It does not prove radius 2 is the unique causal explanation. Radius 3 can encode a function that ignores its outer bits and is observationally equivalent.
3. The selected model class is restricted to one-dimensional translation-invariant neighborhoods.
4. The experiment does not establish that natural systems are binary cellular automata.
5. It does not discover the transition mechanism without assumptions: the candidate model family and majority-table learner are specified by the experimenter.

## Key finding: predictive sufficiency is not causal uniqueness

The validation procedure selects the smallest adequate model, not a uniquely proven ontology. The near tie between radii 2 and 3 is evidence that observations can support a compact predictive explanation while leaving larger equivalent descriptions possible.

## Decision

This is a successful robustness test for this limited synthetic setting. Keep experimental and separate from canonical Ω-Math v0.9. Do not promote the binary carrier candidate on this result alone.

## Next tests

1. Nonuniform graph topology: each cell has a different neighborhood.
2. Time-varying edges: interactions appear and disappear.
3. Interventions: perturb one candidate cause while holding other conditions fixed.
4. Latent mediators: compare direct and hidden-variable explanations.
5. Pattern events: quantify birth, persistence, merger, splitting and disappearance.
6. Report a set of compatible models when evidence cannot distinguish them.

The core discipline is to distinguish a good predictor from a uniquely identified mechanism.
