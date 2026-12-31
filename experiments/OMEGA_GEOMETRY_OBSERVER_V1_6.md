# Ω-GEOMETRY Observer v1.6 — bounded multi-fault hypotheses and abstention

## Status

**Implemented and locally executed synthetic experiment.** This is a numerical prototype, not a validated physical sensor-fault detector.

## Purpose

Extend v1.5's single-fault hypothesis family to zero, one, or two excluded observers. Add an explicit abstention state when retained observations do not identify a 4D state or when a proposed fault isolation is insufficiently separated.

## Model

Each observer is an ideal 3D hyperplane projection in R⁴, represented by a 3×4 orthonormal matrix `P_i`, with known positive-definite 3×3 covariance `Σ_i`:

`y_i = P_i x + ε_i`.

For each excluded subset `F` with `|F| ≤ 2`, the engine retains all observers outside F, whitens by each retained observer's Cholesky covariance factor, requires rank 4, estimates x by least squares, scores only retained-observer residuals, and adds a fixed complexity penalty of 12 per excluded observer. Excluded observers are checked using predictive Mahalanobis residuals, with threshold 11.345. Isolation requires a score margin of at least 3 and every excluded observer to clear the residual threshold.

If no retained full-rank subset exists, or a proposed isolation lacks separation, output is `INSUFFICIENT_EVIDENCE`. The penalty and thresholds are engineering choices for this synthetic campaign, not calibrated universal constants.

## Fault versus state change

A simultaneous state change shared by all observers is represented by a different x. It is not a sensor fault if all observations remain consistent with that new state. A single snapshot cannot distinguish a genuine physical transition from a coordinated common-mode sensor bias that produces exactly the same observation vector. That ambiguity requires temporal, external-reference, or independent process information.

## Local deterministic checks

`SELF_TESTS 5` — PASS:
- clean observations reconstruct and classify as healthy;
- one injected observer fault is isolated;
- two injected observer faults are isolated;
- rank-deficient geometry returns insufficient evidence;
- a common state transition shared by all observers is accepted as a new healthy state.

## Randomized Monte Carlo campaign

Four seeded campaigns, 1,350 eligible six-observer geometries in total. Each observer normal was sampled from a 4D Gaussian and normalized; each covariance was generated as `M Mᵀ × 0.025 + 0.08 I`. Geometries were retained only if every two-observer removal left a rank-4 design. The synthetic state and Gaussian noise were redrawn per trial. Fault vectors were independent random additive perturbations scaled by 2.5.

| Measure | Result |
|---|---:|
| Clean false isolation | 14 / 1,350 = 1.04% |
| Clean abstention | 38 / 1,350 = 2.81% |
| Exact single-fault isolation | 1,074 / 1,350 = 79.56% |
| Exact two-fault isolation | 1,172 / 1,350 = 86.81% |

These are empirical rates for this specific synthetic distribution and fixed thresholds. They are not estimates for real equipment or other fault magnitudes, noise distributions, observer counts, or geometries. Single- and double-fault rates count exact isolation only.

## Limitations and next gates

- At most two faulty observers are modelled. Three or more faults are outside the hypothesis family and may be misclassified.
- Fixed penalty and thresholds require calibration across fault magnitudes, noise distributions and geometry classes.
- Random Gaussian normals and synthetic covariance matrices do not represent a measured sensor population.
- Observer errors are assumed independent across observers.
- A coordinated common-mode bias can be observationally equivalent to a real state change in one simultaneous snapshot.
- No temporal drift model, fault onset model, or external reference channel is implemented.
- The detector uses finite subset search, not a proof of global optimality under arbitrary faults.

Next validation gate: stratify randomized tests by fault magnitude, observer count, condition number and covariance anisotropy; report confusion matrices and confidence intervals; add temporal consistency only after defining an independently testable state-transition model.
