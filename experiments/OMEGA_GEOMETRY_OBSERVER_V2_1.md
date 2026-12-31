# Ω-GEOMETRY Observer v2.1 — active model discrimination
Date: 2027-01-01

## Purpose
v2.0 selected observations to reduce posterior uncertainty. v2.1 tests a different question: can the system choose an observation that best distinguishes two competing, explicitly pre-registered model predictions?

## Experimental model
Two hypotheses predict a candidate observation:
- H0: nominal projected state, y = P x + ε.
- H1: the same state plus a specified model discrepancy, y = P(x + δu) + ε.

Each candidate has a 3×4 projection P and known positive diagonal covariance C. Its discrimination score is the squared Mahalanobis distance:
D² = (P δu)ᵀ C⁻¹ (P δu).
The active policy selects the candidate with maximum D². The comparator selects a uniformly random candidate from the same pool. After measurement, both use the equal-prior Gaussian likelihood-ratio classifier.

This is a controlled test with a pre-registered discrepancy direction u. It does not solve the harder problem of discovering an unknown discrepancy direction.

## Reproduction
- Engine: omega_geometry_observer_v2_1.py
- Runner: omega_geometry_observer_v2_1_campaign.py
- Seed: 20270111
- Trials: 500
- Candidate pool: 80 per trial
- Repetitions: 20 observations under each hypothesis and policy per trial
- Candidate noise variances: independent uniform draws on [0.35, 0.9]
- Discrepancy magnitude: uniform on [0.6, 1.4]
- Deterministic self-tests: 5/5 passed.

## Results
- Active-selection classification accuracy: 78.04%.
- Random-selection classification accuracy: 70.73%.
- Absolute accuracy improvement: 7.31 percentage points.
- Mean squared Mahalanobis separation: active 2.6403; random 1.3599.
- Active selection produced greater separation in 496/500 trials.
- H0 false-positive rate: active 22.13%; random 29.07%.

## Interpretation
The experiment supports a narrow conclusion: when a plausible discrepancy direction is already specified, choosing the observer that maximizes predicted statistical separation improves discrimination compared with random selection in this synthetic setting.

The false-positive rate remains high (22.13%). Therefore this classifier is not suitable for autonomous fault declarations. A production mechanism needs calibrated thresholds, an abstention region, multiple observations, and validation against misspecified covariance and unknown discrepancy directions.

## Limitations
- Synthetic linear projections only; no physical sensor data.
- The discrepancy direction is supplied to the selector, not discovered by it.
- Gaussian independent noise and known covariance are assumed.
- Only one selected observation is used for the decision.
- Equal priors are assumed.
- Results do not establish real-world fault-detection performance.

## Next step
v2.2 should add a likelihood-ratio abstention band and sequential evidence accumulation. The campaign should optimize sensitivity at a predeclared false-positive ceiling, rather than maximizing accuracy alone.
