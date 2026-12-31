# Ω-GEOMETRY Observer v1.4
## Active information acquisition, contradiction diagnostics, and single-observer resilience

**Status:** implemented; local deterministic suite **31/31 PASS**. A seeded 20,000-trial Monte Carlo run was executed. Results are synthetic and conditional on the declared linear-Gaussian observation model.

## 1. What v1.4 adds

The v1.3 full 3×3 covariance model is retained. v1.4 adds four mechanisms:

1. **Active information acquisition:** choose the next observer by expected reduction in posterior covariance trace per unit cost.
2. **Weak-direction awareness:** the objective uses the full posterior covariance, so poorly constrained directions contribute more uncertainty.
3. **Contradiction diagnostics:** leave-one-observer-out prediction and a predictive Mahalanobis residual.
4. **Failure audit:** remove each observer in turn and test whether the remaining system still identifies all four state dimensions.

A covariance adaptation helper downweights observers whose leave-one-out residual exceeds the declared threshold. It is deliberately a diagnostic heuristic, not a proven fault-isolation algorithm.

## 2. Active selection objective

For a full-rank design, the posterior covariance under the known independent observer-noise model is
\[
C_x=F^{-1},\qquad F=\sum_iP_i^T\Sigma_i^{-1}P_i.
\]

The selector evaluates candidate observers using
\[
\frac{\operatorname{tr}(C_{x,\mathrm{before}})
-\operatorname{tr}(C_{x,\mathrm{after}})}{c_{\mathrm{candidate}}}.
\]

When the initial design is rank-deficient, the first rank-completing candidate is scored by inverse posterior trace after addition. Candidate normals and covariance/cost types come from finite declared catalogues. This is a greedy finite search, not a global optimum.

## 3. Controlled active-selection result

Initial observer normal: \((1,0,0,0)\), covariance \(\operatorname{diag}(0.04,0.09,0.16)\), cost 1.

With budget 4, the selector added three observers. Their normals were:
- \((0,1,0,0)\)
- \((1,1,0,0)\)
- \((1,-1,0,0)\)

Each selected observer used the catalogue's precise covariance and cost 1.

| Metric | Initial | Final |
|---|---:|---:|
| Rank | 3 | 4 |
| Condition number | infinite | 1.41421 |
| Trace of posterior covariance | not finite | 0.10250 |
| Total cost | 1 | 4 |

The first added observer completed rank 4. The following two reduced posterior covariance trace further. All choices were within budget.

## 4. Contradiction diagnostic

For observer \(i\), the system reconstructs the state without that observer, then computes the residual against its measurement. The predictive residual covariance includes both the observer's own covariance and uncertainty propagated from the leave-one-out state estimate:
\[
S_i=\Sigma_i+P_iC_{x,-i}P_i^T.
\]

The statistic is \(r_i^TS_i^{-1}r_i\). A threshold of 11.345 is used as a nominal 99% chi-square threshold with 3 degrees of freedom.

A synthetic large perturbation was injected into one observer. The target observer was flagged. **All three observers were flagged in this minimal three-observer example**, because the corrupted measurement also contaminated the leave-one-out estimates used to test the other observers. This is an important limitation: with limited redundancy, a contradiction can be detected without uniquely identifying its source.

The covariance adaptation helper inflates the covariance of every flagged observer, reducing their weight. It must not be treated as automatic fault isolation or trusted without independent redundancy and follow-up validation.

## 5. Single-observer failure audit

The four-observer selected design was tested by removing each observer separately.

| Failed observer | Remaining rank | Full 4D recovery |
|---:|---:|---|
| 1 | 4 | Yes |
| 2 | 4 | Yes |
| 3 | 4 | Yes |
| 4 | 4 | Yes |

After any single observer failure, the remaining system stayed identifiable. The worst reported remaining condition number was approximately 1.633 and posterior covariance trace was approximately 0.14333. This is a property of this constructed design, not a universal guarantee.

## 6. Monte Carlo validation

The final selected design was tested against 20,000 independent Gaussian-noise trials with seed `20270102`.

| Metric | Result |
|---|---:|
| Trials | 20,000 |
| Reconstruction RMSE | 0.320775 |
| Norm of mean reconstruction error | 0.000570 |
| Relative Frobenius difference: empirical vs predicted covariance | 1.7336% |

The empirical covariance agrees closely with the covariance predicted by the GLS model in this synthetic test. This does not validate a real sensor noise model.

## 7. Verification

Local deterministic suite: **31 passed, 0 failed**.

Coverage includes:
- orthonormal projection basis and perpendicularity;
- rank, exact reconstruction and covariance properties;
- invalid covariance, normal, cost and measurement rejection;
- candidate-grid canonicalization;
- active rank completion and budget enforcement;
- leave-one-out testability and clean-residual behavior;
- detection of a deliberately injected large contradiction;
- covariance inflation for flagged observations;
- single-observer failure checks;
- Monte Carlo covariance agreement.

## 8. Limitations and next validation

1. Observer noises are assumed independent across observers.
2. Covariance matrices are known and fixed during each reconstruction; online covariance learning is not implemented.
3. Leave-one-out residual flags can spread when a faulty observer contaminates the other leave-one-out estimates.
4. Covariance inflation is a heuristic; a robust estimator or explicit fault-hypothesis comparison is needed for reliable isolation.
5. Costs and candidate covariance types are synthetic catalogue values.
6. The selector is greedy and finite-grid.
7. No physical sensor calibration or field test has been performed.

**Next step:** v1.5 should compare explicit fault hypotheses (healthy, each single-observer fault, and selected multi-fault cases), use robust consensus or a robust loss, and test whether the faulty observer can be identified without spreading flags. It should also add online covariance estimation from calibration data.

## 9. Reproducibility

Run:

    python experiments/omega_geometry_observer_v1_4.py

Requires Python 3.10+ and NumPy. Monte Carlo trial count and seed are fixed in the runner.
