# Ω-GEOMETRY Observer v2.2 — sequential active model testing
Date: 2027-01-01

## Purpose
v2.2 combines active observer selection with a sequential likelihood-ratio test. The system chooses a candidate projection that best separates two pre-registered hypotheses, observes the result, accumulates evidence, and stops when a decision threshold is crossed or the observation budget is exhausted.

## Statistical model
For each selected observer, H0 predicts mean m0 and H1 predicts mean m1. Noise is Gaussian with known positive-definite covariance C, shared by both hypotheses. The log-likelihood increment is LLR_i = (m1-m0)^T C^-1 (y - (m0+m1)/2). Cumulative LLR is compared with Wald thresholds upper=ln((1-beta)/alpha), lower=ln(beta/(1-alpha)). With alpha=0.05 and beta=0.10, crossing upper selects H1; crossing lower selects H0. Otherwise the result is UNRESOLVED at the observation budget.

The active policy maximizes squared Mahalanobis separation over the current candidate pool. The baseline chooses uniformly at random.

## Reproducible campaign
- Engine: omega_geometry_observer_v2_2.py
- Runner: omega_geometry_observer_v2_2_campaign.py
- Seed: 20270112
- Trials per policy and hypothesis: 1,000
- Candidate pool per observation: 80
- Maximum observations: 12
- Nominal Wald settings: alpha=0.05, beta=0.10
- Discrepancy magnitude uniform [0.7, 1.3]; direction normalized Gaussian in R4.
- Candidate projection normals Gaussian in R4; diagonal noise variances uniform [0.35, 0.9].
- Synthetic linear-Gaussian data; hypotheses and covariance known to the test harness.

## Results
| Policy | Truth | Correct | Wrong | Unresolved | Mean observations |
|---|---|---:|---:|---:|---:|
| Active | H0 | 97.6% | 2.4% | 0.0% | 2.876 |
| Active | H1 | 94.4% | 4.8% | 0.8% | 3.330 |
| Random | H0 | 98.0% | 2.0% | 0.0% | 4.726 |
| Random | H1 | 87.9% | 5.8% | 6.3% | 5.322 |

## Interpretation
Active selection improved correct H1 detection by 6.5 percentage points (94.4% vs 87.9%). It used fewer observations on average: 3.330 vs 5.322 under H1 and 2.876 vs 4.726 under H0. Active H0 false-positive rate was 2.4%, slightly above random's 2.0%; it does not dominate every metric. Unresolved H1 cases fell from 6.3% to 0.8%.

The nominal alpha=0.05 threshold is not an empirical guarantee here. The finite-sample active H0 false-positive estimate was 2.4% (24/1000). Further calibration and coverage tests are required.

## Limitations
Linear Gaussian observations, known covariance, two fixed pre-registered hypotheses, candidate pools from the same model family. No correlated noise, model misspecification, unknown covariance, sensor costs, latency, or adversarial faults. Repeated candidate selection and stopping can alter operating characteristics. No physical sensor validation.

## Decision
v2.2 demonstrates a working synthetic loop for active sequential discrimination between two specified models. It is not a general self-correction mechanism and must not be described as autonomous scientific reasoning.

## Next step
v2.3 should add a third data-generating mechanism that is neither H0 nor H1. The system should return MODEL_INADEQUATE / ABSTAIN rather than force an H0/H1 decision. Calibrate false classifications under that mechanism and compare active vs random selection.
