# Ω-GEOMETRY Observer v0.8 — stable reconstruction and conditioning

## Purpose

Version 0.8 advances from exact identifiability to numerical reliability. It replaces the normal-equation reconstruction used in v0.7 with a Householder QR least-squares solver and adds singular-value and condition-number diagnostics.

## Model

For observer matrices \(P_i\in\mathbb{R}^{3\times4}\), measurements are \(y_i=P_i x\). Stacking observers gives \(Ax\approx y\). Unique identifiability in the noiseless linear model requires \(\operatorname{rank}(A)=4\).

The implementation solves the least-squares problem using Householder QR. Singular values are estimated from the eigenvalues of \(A^T A\) using Jacobi rotations. The latter is a diagnostic only: forming \(A^T A\) squares the condition number and can lose accuracy for ill-conditioned systems.

## Results

The local standard-library deterministic suite returned **31/31 PASS**.

For the tested coordinate observer pair XYZ+XYW, singular values were approximately:

\[
(\sqrt{2},\sqrt{2},1,1)
\]

and the 2-norm condition number was approximately \(1.4142\). This is a well-conditioned test configuration.

The implementation also tests:
- full-rank and rank-deficient observer combinations;
- exact reconstruction and redundant observations;
- singular-value ordering and condition diagnostics;
- deterministic small measurement perturbations;
- rejection of invalid, underdetermined, and rank-deficient inputs.

## Interpretation and limits

1. QR avoids explicitly solving the normal equations and is generally more numerically stable for least squares.
2. The condition number describes sensitivity of the linear system, but the finite tests do not establish robustness for every observer geometry or noise distribution.
3. The singular-value diagnostic uses \(A^T A\), so it is less reliable for severely ill-conditioned matrices than a direct SVD. A direct SVD implementation or trusted numerical library should be used for high-precision audits.
4. The reported 31/31 result is a deterministic software test, not a mathematical proof or physical validation.
5. The model remains a family of linear projections in \(\mathbb{R}^4\); no claim is made that these are physical sensors or that physical space has four dimensions.

## Next gate

Construct observer families with controlled near-dependencies, measure error amplification over multiple noise magnitudes and directions, and compare QR reconstruction against high-precision reference calculations. Add direct SVD or a validated numerical backend before making strong claims about ill-conditioned cases.
