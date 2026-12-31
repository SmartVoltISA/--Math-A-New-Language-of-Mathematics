# Ω Observer — physical-law transfer experiment v1
Date: 2027-01-01

## Executive result
The v2.5 residual classifier was tested on synthetic data generated from four textbook physical models. It did **not** pass a general physical-transfer robustness gate. It detects some structured mean changes, but struggles with local sensor bias, noise inflation, and out-of-family mechanisms. The collision model is especially uninformative for several classes because its selected observables are constant across the sampled time index.

This is a test of a generic residual/model-selection mechanism on physics-generated data. It is not evidence that Ω has discovered, derived, or validated physical laws.

## Physical models and independent equation checks
1. Newtonian projectile motion: x=v cos(theta)t; y=v sin(theta)t−(1/2)gt².
2. Harmonic oscillator: x=A cos(ωt), v=−Aω sin(ωt), ω²=k/m; total energy checked.
3. One-dimensional elastic collision: standard momentum- and kinetic-energy-conserving velocity equations.
4. RC charging: Vc=V(1−exp(−t/RC)); I=(V/R)exp(−t/RC); KVL checked.

Independent numerical invariant checks:
- Projectile trajectory equation max error: 0.
- Oscillator relative energy range: 6.80×10⁻¹⁶.
- Collision momentum relative error: 1.58×10⁻¹⁶.
- Collision kinetic-energy relative error: 0.
- RC KVL max relative error: 1.48×10⁻¹⁶.
- RC time constant: 0.47 s.

These near-zero errors are expected because the synthetic trajectories are generated directly from the analytic equations. They verify implementation consistency, not empirical physics.

## Ω diagnostic campaign
- 4 systems × 9 conditions × 200 trials × 2 seeds = 14,400 trials.
- Seeds: 20270131 and 20270201.
- Effect strengths sampled from {0.35, 0.65, 1.0}.
- Correlated noise and covariance mismatch introduced randomly.
- The v2.5 classifier and its fixed thresholds were used without retraining.
- INSUFFICIENT_EVIDENCE and MODEL_INADEQUATE are counted as abstentions.

## Selected aggregate outcomes (400 trials per system and condition)
Correct exact labels:
| System | H0 | State change | Gain | Nonlinear |
|---|---:|---:|---:|---:|
| Projectile | 173/400 | 261/400 | 196/400 | 204/400 |
| Oscillator | 165/400 | 196/400 | 179/400 | 199/400 |
| Collision | 231/400 | 259/400 | 0/400 | 0/400 |
| RC circuit | 204/400 | 221/400 | 180/400 | 203/400 |

Mixed state-change + gain was classified as the corresponding mixed candidate:
- Projectile: 365/400.
- Oscillator: 303/400.
- Collision: 0/400.
- RC circuit: 298/400.

The collision case has constant velocity/energy summaries across the eight sample slots, so gain/nonlinear mechanisms are not identifiable from those observables. This is a design limitation of the experiment, not evidence against the physical law.

Local observer faults and noise inflation were poorly identified across the systems. Unknown mechanisms were often incorrectly accepted as H0. The classifier's abstention rate was high. Full confusion counts are available in the accompanying raw campaign output.

## Interpretation and limits
1. The direct physical invariants pass because the analytic equations are implemented consistently.
2. Ω v2.5 transfers partially to state-change, gain, nonlinear, and selected mixed mean signatures.
3. It does not reliably separate measurement noise from physical change.
4. It does not reliably identify local sensor bias in this encoding.
5. It does not reliably reject unknown mechanisms; some unknown cases are classified as H0.
6. The experiment uses synthetic trajectories, simplified sensor channels, fixed thresholds, and no laboratory data.

## Decision
**Physical transfer robustness: NOT PASSED.**
The current Ω v2.5 classifier is not validated for physical diagnostics. It may remain a research prototype for structured residual comparison and abstention.

## Next experiment
Build a physics-aware residual layer with dimensionally consistent observables and explicit covariance estimation. For each physical system, include nonconstant observables and independent sensor channels. Separate physical parameter/state changes, sensor calibration/bias, noise/covariance changes, and model-form error. Calibrate on a dedicated set and evaluate on locked held-out conditions. A physical laboratory dataset is required before any real-world diagnostic claim.
