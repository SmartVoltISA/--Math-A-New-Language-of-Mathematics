# Ω-GEOMETRY Observer v1.5
## Fault-hypothesis comparison and robust reconstruction

**Status:** implemented; local deterministic suite **14/14 PASS**. Seeded 20,000-trial Monte Carlo check executed. Results are synthetic and conditional on the declared linear observation model.

## 1. Purpose

v1.4 detected contradictory measurements but its leave-one-out residual flags could spread across multiple observers. v1.5 adds explicit competing hypotheses:
- all observers healthy;
- observer 0 faulty;
- observer 1 faulty;
- …;
- observer n−1 faulty.

For each single-fault hypothesis, the candidate observer is excluded from state estimation. The remaining observers estimate the state. Predictive residuals are then calculated for every observer.

## 2. Mathematical model

Each observer supplies:
\[
y_i=P_ix+\varepsilon_i,\qquad \operatorname{Cov}(\varepsilon_i)=\Sigma_i,
\]
with independent observer noise and positive-definite within-observer covariance.

For a proposed healthy subset \(H\), generalized least squares uses Cholesky whitening:
\[
A_i=L_i^{-1}P_i,\quad b_i=L_i^{-1}y_i,\quad
\hat x_H=\arg\min_x\sum_{i\in H}\|A_ix-b_i\|^2.
\]

The covariance prediction is \(C_H=(A_H^TA_H)^{-1}\), provided the subset has rank 4.

For observer i, predictive residual covariance is:
\[
S_i=\Sigma_i+P_iC_HP_i^T,
\]
and the squared Mahalanobis residual is:
\[
d_i^2=(y_i-P_i\hat x_H)^TS_i^{-1}(y_i-P_i\hat x_H).
\]

The candidate-fault hypothesis is scored by the capped residual sum of the retained observers. The excluded observer must independently exceed the configured threshold (default 11.345, nominal 99% chi-square threshold with 3 degrees of freedom). A score margin is also required before isolation is declared.

This is a transparent single-fault hypothesis heuristic, not a general maximum-likelihood fault detector. It assumes at most one faulty observer and known covariance matrices.

## 3. Controlled injected-fault experiment

Four complementary observers measure the same synthetic 4D state:
\[
x=(0.7,-1.2,2.1,3.3).
\]

A large deterministic corruption \((2.5,-2,3)\) was added to observer index 2. The hypotheses produced:

| Hypothesis | Score |
|---|---:|
| Observer 2 faulty | 0.0000 |
| Observer 0 faulty | 34.0350 |
| Observer 1 faulty | 34.0350 |
| Observer 3 faulty | 34.0350 |
| All healthy | 87.6718 |

The best hypothesis correctly identified observer index 2. The score margin over the next hypothesis was 34.035. The robust reconstruction excluded that observer and recovered the known state with Euclidean error approximately \(1.37\times10^{-15}\) (floating-point precision).

On clean, uncorrupted measurements, the system did not isolate a fault.

## 4. Redundancy / failure check

The four-observer configuration was tested by removing each observer in turn. All four remaining three-observer subsets retained rank 4 in this coordinate-hyperplane example. Therefore any single observer could be removed without losing identifiability.

This is a property of this deliberately complementary design, not a guarantee for arbitrary observer layouts.

## 5. Monte Carlo covariance check

With clean measurements, 20,000 independent Gaussian trials were run using seed `20270103`.

| Metric | Result |
|---|---:|
| Trials | 20,000 |
| Reconstruction RMSE | 0.299588 |
| Norm of mean reconstruction error | 0.002212 |
| Relative Frobenius difference: empirical vs predicted covariance | 2.2593% |

The empirical covariance is close to the GLS prediction under the synthetic noise assumptions. This is a numerical consistency check, not physical calibration.

## 6. Verification

Local deterministic suite: **14 passed, 0 failed**.

Coverage includes projection basis orthonormality, exact clean reconstruction, full-rank design, injected single-fault identification, exclusion and state recovery, no false isolation on clean data, single-observer failure redundancy, invalid covariance and measurement rejection, rank-deficient subset rejection, and Monte Carlo covariance agreement.

## 7. Limits and interpretation

1. Only the **single-fault** hypothesis family is implemented. Multiple simultaneous faults are not reliably isolated.
2. Faults are modeled as arbitrary additive measurement corruption; sensor drift, stuck channels, timing errors and model mismatch are not separately classified.
3. Covariance matrices are treated as known and correct.
4. The threshold is nominal under a Gaussian predictive-residual approximation; multiple hypothesis testing and finite-sample calibration are not fully addressed.
5. The score is a robust heuristic, not a calibrated posterior probability.
6. A fault is isolated only when the best hypothesis has a positive score margin and the excluded observer exceeds the residual threshold.
7. No physical sensors or field measurements have been tested.

**Next validation gate:** evaluate false-positive and false-negative rates over many randomized sensor geometries, noise levels and fault magnitudes; add explicit multi-fault hypotheses only after the single-fault detector is calibrated. A robust estimator should not automatically suppress a sensor based on one uncalibrated score.

## 8. Reproducibility

Run:

    python experiments/omega_geometry_observer_v1_5.py

Requires Python 3.10+ and NumPy. The self-tests, fault injection and Monte Carlo seed are fixed in the runner.
