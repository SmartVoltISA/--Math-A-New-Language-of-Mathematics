# Ω-GEOMETRY Observer v2.4 — multi-mechanism diagnostics
Date: 2027-01-01

## Purpose
v2.4 expands model-adequacy checking from a binary H0/H1 comparison to a small, predeclared set of competing explanations:
- H0: nominal state;
- STATE_CHANGE: a specified alternative state;
- LOCAL_OBSERVER_FAULT: one observer identity has a persistent additive measurement bias;
- COMMON_GAIN: all measurements share a multiplicative gain change;
- NOISE_INFLATION: measurement covariance is uniformly inflated;
- NONLINEAR_RESPONSE: a quadratic response term is added.

If the best and second-best penalized scores differ by less than 0.5, the result is INSUFFICIENT_EVIDENCE.

## Scoring
Measurements are whitened by each observer's declared covariance. Each mechanism is fitted using its specified low-dimensional parameters and scored by residual energy plus a complexity penalty. One-parameter alternatives use penalty 15; local-observer bias uses penalty 8 per three fitted bias parameters. This is an engineering model-selection score, not a calibrated likelihood-ratio test or universal significance threshold.

## Reproducible main campaign
- Engine: omega_geometry_observer_v2_4.py
- Runner: omega_geometry_observer_v2_4_campaign.py
- Seed: 20270114
- Trials: 250 per mechanism (1,500 total)
- Observer bank: 8 stable observer identities
- Observations per trial: 40, cycling through the bank
- Four deterministic self-tests passed (4/4)
- Observation noise is Gaussian; each observer has fixed diagonal covariance with variances sampled from [0.01, 0.04].
- The mechanism strengths and state vectors are explicitly specified in the campaign source.

## Main results

| True mechanism | Correct classification | Wrong classification | Abstention |
|---|---:|---:|---:|
| H0 | 91.6% | 4.8% | 3.6% |
| STATE_CHANGE | 100.0% | 0.0% | 0.0% |
| LOCAL_OBSERVER_FAULT | 100.0% | 0.0% | 0.0% |
| COMMON_GAIN | 100.0% | 0.0% | 0.0% |
| NOISE_INFLATION | 100.0% | 0.0% | 0.0% |
| NONLINEAR_RESPONSE | 100.0% | 0.0% | 0.0% |

For H0, the 4.8% wrong classifications were NOISE_INFLATION; 3.6% were abstentions.

## Held-out seed sensitivity
Three additional seeds were tested with 100 trials per mechanism each:
- seed 20270115: H0 correct 83%, wrong 8%, abstain 9%;
- seed 20270116: H0 correct 92%, wrong 3%, abstain 5%;
- seed 20270117: H0 correct 94%, wrong 2%, abstain 4%.
The five non-H0 mechanisms were classified correctly in all 300 held-out trials per mechanism across these three seeds. These strong results reflect deliberately separated, correctly specified synthetic mechanisms; they must not be generalized to weaker or overlapping real-world effects.

## Interpretation
The prototype separates the six specified synthetic mechanisms under the campaign settings. H0 false positives remain nonzero and vary by random seed. This indicates that the complexity penalty and abstention margin need calibration, especially under nominal noise.

## Important limitations
- The mechanism catalogue is closed and known in advance; this is not open-ended discovery of unknown causes.
- The synthetic effects are strong and structurally distinct. Real faults may overlap or combine.
- Covariances are known, diagonal, fixed per observer, and independent.
- The observer bank and measurement model are linear except for the explicitly specified quadratic response.
- No adversarial, correlated, drifting, missing, or real sensor data were tested.
- The score penalties and ambiguity margin are engineering choices, not statistically calibrated guarantees.
- Perfect classification of the five non-H0 classes in this campaign is not evidence of perfect real-world diagnosis.

## Decision
v2.4 is a working synthetic multi-mechanism diagnostic prototype. It demonstrates a method for comparing several named failure explanations and abstaining when the best two explanations are too close. It does not establish general self-correction or autonomous scientific reasoning.

## Next step
v2.5 should test mixtures and ambiguity: combine two mechanisms, weaken effect sizes, introduce correlated noise and unknown covariance, and include a genuinely unmodelled mechanism. Use held-out seeds and report confusion matrices, calibration, and abstention-versus-error trade-offs. Do not tune thresholds on the final evaluation set.
