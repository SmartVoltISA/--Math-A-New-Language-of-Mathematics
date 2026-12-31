# Ω-GEOMETRY Observer v1.9 — model-boundary detection and active observer selection
Date: 2027-01-01

## Purpose
Extend the bounded fault detector to three excluded observers, expose the boundary of its supported fault-count model, and rank candidate observer orientations by their improvement to the weakest observable state direction.

## New statuses
- `FAULT_COUNT_LIMIT_REACHED`: the best supported hypothesis excludes the maximum configured number of observers. This is a boundary warning, not proof that the exact number of faults equals the maximum.
- `MODEL_INADEQUATE`: the retained-observer residual remains excessive under the configured reduced-score gate.
- `INSUFFICIENT_EVIDENCE`: rank or hypothesis separation is inadequate.

## Active observer selection
For each candidate normal, the engine adds its 3D projection basis to the current design matrix and ranks candidates by the smallest singular value, then by regularized log determinant. The smallest singular value is the primary criterion: it measures improvement of the weakest observable direction. This is a geometric design score, not a guarantee of fault independence or sensor quality.

## Deterministic checks
`self_tests(): 6/6 PASS`:
1. clean state returns healthy;
2. one injected fault is isolated;
3. two injected faults are isolated;
4. three injected faults reach the supported fault-count boundary;
5. rank-deficient geometry abstains;
6. candidate observer selection improves the smallest singular value in a seeded test.

## Seeded stress campaign
Seed 20270109; 200 eligible geometries; seven observers; independent Gaussian noise and fault vectors; fault amplitude scale 2.5. Every geometry retained rank 4 after any three observers were excluded.

| Measure | Result |
|---|---:|
| Exact one-fault isolation | 175/200 (87.5%) |
| Exact two-fault isolation | 175/200 (87.5%) |
| Three-fault cases reported at model boundary | 199/200 (99.5%) |
| Four-fault cases reported at model boundary | 145/200 (72.5%) |
| Four-fault cases falsely reported as isolated within model | 0/200 |
| Four-fault cases classified model-inadequate | 54/200 |

Clean-data status breakdown from a separate replay of the same seeded clean sequence: 193/200 HEALTHY, 7/200 INSUFFICIENT_EVIDENCE, and 0 false fault isolations. The campaign summary's clean non-healthy counter is not used as a false-positive estimate. Results are synthetic and are not real-world detection rates.

## Active selection campaign
Seed 88; 100 random starting geometries; 60 candidate observer orientations per geometry. Selecting the highest-ranked candidate increased the smallest singular value in 100/100 cases. Mean increase: 0.39749; minimum increase: 0.28913. This tests geometric conditioning only, not physical sensor reliability.

## Limitations
- A boundary warning cannot distinguish exactly three faulty observers from four or more without additional independent information.
- The reduced-residual adequacy threshold is a heuristic and is not calibrated.
- Fault vectors and noise are synthetic and independent.
- Candidate selection assumes candidate orientations can actually be deployed and that their noise/covariance is comparable. The current ranking uses geometry only.
- No physical sensor validation has been performed.

## Decision
v1.9 improves honesty at the fault-count boundary and provides a first active geometry-selection mechanism. Keep it experimental. Before using it for decisions, calibrate thresholds, include candidate covariance in selection, test correlated/common-mode failures, and validate on physical or representative recorded sensor data.
