# Ω-GEOMETRY Observer v0.9 — near-dependence and noise amplification

## Research question

Does full rank guarantee useful reconstruction when observers are nearly dependent?

No. Full rank guarantees unique recovery in the exact linear model, but the inverse can be highly sensitive to measurement error.

## Controlled construction

The first observer is XYZ:

\[
P_1=\begin{bmatrix}1&0&0&0\\0&1&0&0\\0&0&1&0\end{bmatrix}.
\]

The second observer is deliberately made nearly redundant:

\[
P_2(\varepsilon)=\begin{bmatrix}1&0&0&0\\0&1&0&0\\0&0&1&\varepsilon\end{bmatrix}.
\]

For every \(\varepsilon>0\), the stacked matrix has rank 4. At \(\varepsilon=0\), both observers lose the W coordinate and the rank falls to 3.

A fixed perturbation of magnitude \(10^{-6}\) is added to the final measurement channel. The reconstruction is performed by Householder QR.

## Numerical results

| ε | Rank | Condition number | 4D reconstruction error |
|---:|---:|---:|---:|
| 10⁻¹ | 4 | 20.05 | 0.00001 |
| 10⁻² | 4 | 200.005 | 0.0001 |
| 10⁻³ | 4 | 2,000.0005 | 0.001 |
| 10⁻⁴ | 4 | 20,000.00005 | 0.01 |
| 10⁻⁵ | 4 | 200,000.000005 | 0.1 |
| 10⁻⁶ | 4 | 2,000,000.0000005 | 1.0 |

These values are for this deliberately constructed matrix and this specific noise direction. They are not universal performance guarantees.

## Main finding

Algebraic identifiability and numerical stability are different properties.

- \(\operatorname{rank}(A)=4\) means exact unique reconstruction is possible.
- A large condition number means small measurement errors can produce much larger reconstruction errors.
- In this construction, reducing ε by a factor of 10 increases the condition number and reconstruction error by approximately a factor of 10.
- At ε=0, the missing dimension is genuinely unobservable and reconstruction is non-unique.

The experiment therefore identifies a practical boundary: full rank alone is not a sufficient engineering acceptance criterion.

## Tests and limitations

The standard-library runner contains 15 deterministic checks for rank, singular-value trend, condition-number trend, noise amplification, exact recovery, and invalid inputs.

The singular values are computed from the eigenvalues of \(A^TA\) using a Jacobi method. This is adequate for the displayed moderate-to-severe cases but can lose relative accuracy for extremely ill-conditioned matrices. A direct SVD from a trusted numerical library is required for stronger numerical certification.

This is a controlled synthetic linear-algebra experiment, not a physical sensor result and not a new theorem.

## Decision rule proposed for later engineering use

Do not accept a reconstruction system on rank alone. Record at least:
1. numerical rank under a declared tolerance;
2. smallest singular value;
3. condition number;
4. reconstruction error under declared noise amplitudes and directions;
5. residual between measurements and reconstructed predictions.

No universal pass/fail threshold is set here; it must depend on measurement units, noise model, and application tolerance.

## Next gate

Implement direct SVD validation, use randomized and adversarial noise directions, compare observer geometries, and derive an application-specific stability threshold.
