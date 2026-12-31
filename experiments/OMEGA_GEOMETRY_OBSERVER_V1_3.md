# Ω-GEOMETRY Observer v1.3
## Full covariance noise, whitening, and Monte Carlo validation

**Status:** implemented; local deterministic suite **26/26 PASS**. A seeded Monte Carlo experiment with 20,000 trials was also executed. This is a synthetic linear observation model, not a physical sensor validation.

## 1. New model

Each observer is defined by a unit-normal direction, a positive-definite symmetric covariance matrix \(\Sigma_i\in\mathbb R^{3\times3}\), and a positive cost. The covariance may contain unequal channel variances and nonzero cross-channel correlations.

The observation equation is
\[
y_i=P_ix+\varepsilon_i,\qquad \operatorname{Cov}(\varepsilon_i)=\Sigma_i.
\]

Assumptions: noise has zero mean; observer noises are mutually independent; each covariance is known and positive definite. Gaussian noise is used by the Monte Carlo generator, while the GLS estimator itself only requires the covariance model for its standard efficiency interpretation.

## 2. Whitening and generalized least squares

For Cholesky factorization \(\Sigma_i=L_iL_i^T\), the whitened block is
\[
A_i=L_i^{-1}P_i,\qquad b_i=L_i^{-1}y_i.
\]

The estimate is computed by least squares on the stacked whitened system:
\[
\hat x=\arg\min_x\sum_i\|L_i^{-1}(P_ix-y_i)\|_2^2.
\]

The information matrix and predicted covariance are
\[
F=\sum_iP_i^T\Sigma_i^{-1}P_i=A_w^TA_w,
\qquad \operatorname{Cov}(\hat x)=F^{-1}
\]
when the stacked design has full column rank. The implementation uses Cholesky solves and `numpy.linalg.lstsq`; it does not explicitly invert each covariance to construct the estimator. The inverse of F is computed only for the predicted covariance diagnostic after full-rank validation.

## 3. Adaptive design

Candidate observers are evaluated using the minimum eigenvalue of the weighted information matrix, with gain divided by candidate cost. The finite candidate catalogue includes correlated and anisotropic positive-definite covariance matrices. Selection remains greedy and finite-grid; it is not a global optimum. The objective is a design heuristic, not a guarantee of minimum error for every task.

## 4. Controlled adaptive result

Initial observer: normal \((1,0,0,0)\), covariance \(\operatorname{diag}(0.04,0.09,0.16)\), cost 1.

The selector added an observer with normal \((0,1,0,0)\), a correlated covariance from the declared catalogue, and cost 1.

| Metric | Initial | After adding observer |
|---|---:|---:|
| Rank | 3 | 4 |
| Condition number | infinite | 1.48507 |
| Minimum information eigenvalue | 0 | 12.48618 |
| Total cost | 1 | 2 |

The selected design reached full identifiability in one addition and exceeded the configured information threshold 0.5.

## 5. Monte Carlo: predicted versus empirical uncertainty

A fixed state \((1.25,-2,0.75,3.5)\) was observed with the selected two-observer design. Independent Gaussian noise was generated from each observer's full 3×3 covariance. The run used seed `20270101` and 20,000 trials.

| Metric | Result |
|---|---:|
| Trials | 20,000 |
| Norm of mean reconstruction error | 0.002172 |
| Reconstruction RMSE | 0.452364 |
| Relative Frobenius difference: empirical vs predicted covariance | 0.014762 (1.48%) |

Predicted covariance:
\[
\begin{bmatrix}
0.039442&0&-0.005020&0.000418\\
0&0.040000&0&0\\
-0.005020&0&0.044824&0.003765\\
0.000418&0&0.003765&0.079686
\end{bmatrix}
\]

The empirical covariance from the 20,000 trials was close to the predicted covariance (relative Frobenius difference 1.48%). This is consistent with the GLS covariance formula under the simulated assumptions. It does not prove the noise model is correct for real sensors.

## 6. Verification

Local deterministic suite: **26 passed, 0 failed**. Tests cover projection basis properties, full-rank and rank-deficient cases, exact reconstruction, covariance symmetry/positive-definiteness/shape validation, correlated covariance acceptance, cost and candidate-grid rules, adaptive rank completion and budget enforcement, finite Monte Carlo covariance, covariance prediction agreement, and zero-mean consistency.

## 7. Limitations

1. Observer errors are assumed mutually independent. Cross-observer correlations require a joint block covariance model.
2. Covariance matrices are assumed known, fixed and positive definite. Estimating covariance from data is not implemented.
3. The Monte Carlo test uses synthetic Gaussian noise and a fixed state; it is not field calibration.
4. Costs are arbitrary units, not market or installation costs.
5. Candidate selection is greedy over a finite grid and fixed covariance catalogue.
6. The condition diagnostic is derived from eigenvalues of the 4×4 Gram/information matrix; direct SVD of the whitened stacked matrix is preferable for extreme ill-conditioning.

## 8. Reproducibility

Run:

    python experiments/omega_geometry_observer_v1_3.py

Requires Python 3.10+ and NumPy. The Monte Carlo seed and trial count are fixed in the runner for reproducibility.
