# Ω-GEOMETRY Observer v1.2
## Heterogeneous observers: noise, weighted reconstruction, and cost-aware selection

**Status:** implemented; local deterministic test suite: 28/28 PASS.  
**Scope:** mathematical/computational model in \(\mathbb R^4\), not a validated physical sensor system.

## 1. What changed from v1.1

v1.1 treated observers as ideal and equally weighted. v1.2 assigns each observer a hyperplane normal \(n_i\in\mathbb R^4\), noise standard deviation \(\sigma_i>0\), and positive acquisition cost \(c_i\). Each observer returns three coordinates: an orthogonal projection onto the 3D hyperplane perpendicular to its normal.

## 2. Measurement and noise model

For observer \(i\):
\[
y_i=P_i x+\varepsilon_i,\qquad P_i\in\mathbb R^{3\times4},\quad P_iP_i^T=I_3.
\]

Assumption: within each observer, the three noise channels are independent, zero-mean, and have common variance \(\sigma_i^2\). Different observers are also assumed independent.

Weighted least squares:
\[
\hat x=\arg\min_x\sum_i\frac{\|P_ix-y_i\|_2^2}{\sigma_i^2}.
\]

Implementation uses `numpy.linalg.lstsq` on the whitened stacked system, not explicit normal-equation inversion.

## 3. Information and observability

\[
F=A_w^TA_w=\sum_i\frac{P_i^TP_i}{\sigma_i^2}.
\]

Its eigenvalues are the squared singular values of the whitened design matrix. The engine reports rank, singular values (square roots of the nonnegative eigenvalues), minimum information eigenvalue, condition number when rank is 4, and total observer cost.

**Numerical qualification:** this is an eigendecomposition of a 4×4 Gram/information matrix. It squares the design-matrix condition number before taking the square root. Near extreme ill-conditioning, direct SVD of the whitened stacked matrix should be authoritative.

## 4. Cost-aware adaptive selection

Candidate normals come from a finite integer grid and are canonicalized by sign and primitive integer representation. Candidate noise levels and costs come from a small declared catalogue.

At each step the greedy selector maximizes:
\[
\frac{\lambda_{\min}(F_{after})-\lambda_{\min}(F_{before})}{c_{candidate}}.
\]

It stops on the requested information threshold, observer-count limit, budget limit, or insufficient gain. This is a transparent heuristic, **not** a globally optimal sensor-placement algorithm. The grid and catalogue constrain the search.

## 5. Controlled results

### 5.1 Adaptive design example

Initial observer normal: \((1,0,0,0)\), \(\sigma=1\), cost 1. The selector chose a second observer with normal \((0,2,-1,-1)\) (normalized internally), \(\sigma=0.5\), cost 1.

| Metric | Initial | After selection |
|---|---:|---:|
| Rank | 3 | 4 |
| Condition number | infinite | 2.23607 |
| Minimum information eigenvalue | 0 | 1.00000 |
| Total cost | 1 | 2 |

A deterministic reconstruction with small fixed perturbations gave Euclidean error **0.00288** for test vector \((1.25,-2,0.75,3.5)\). This is one reproducible example, not a statistical guarantee.

### 5.2 Unequal-noise weighted vs unweighted reconstruction

Three observers used \(\sigma=(0.05,1,2)\) and deterministic perturbations. For the same synthetic measurements:

| Method | Euclidean reconstruction error |
|---|---:|
| Weighted least squares | 0.26288 |
| Unweighted least squares | 0.76035 |

In this constructed case, weighting reduced error by about 65.4%. This is not universal: WLS is efficient under the stated noise model; misspecified noise assumptions can make weighting harmful.

## 6. Verification

Local deterministic test suite: **28 passed, 0 failed**. Coverage: projection basis properties; rank and degeneracy; noise scaling and cost aggregation; invalid input rejection; exact reconstruction and rank-deficient rejection; canonical candidate grid; adaptive rank completion, target attainment, budget and count limits; finite WLS output.

## 7. Explicit limits / next validation

1. Noise is isotropic within each observer; real sensors may need a full 3×3 covariance matrix.
2. Observer errors are assumed independent; correlated sensors require a joint covariance model.
3. Costs are arbitrary positive units; no real procurement or installation data are included.
4. Selection is greedy over a finite grid and finite noise/cost catalogue.
5. No physical sensor calibration or real-world experiment has been performed.
6. The information eigenvalue is a design criterion, not a complete measure of every downstream task's error.

**Next extension:** v1.3 should accept full per-observer covariance matrices, whiten each block with a Cholesky factor, and compare predicted covariance \(F^{-1}\) with empirical Monte Carlo reconstruction error.

## 8. Reproducibility

Run:

    python experiments/omega_geometry_observer_v1_2.py

Requires Python 3.10+ and NumPy.
