# Ω-GEOMETRY Observer v1.0 — geometry-aware observer placement

## Objective

Move from evaluating a fixed observer family to selecting an additional observer that improves the stability of 4D reconstruction.

## Geometric model

Each observer is an orthogonal projection onto a 3D hyperplane in \(\mathbb{R}^4\). A unit normal \(n\in\mathbb{R}^4\) defines that hyperplane:

\[
H_n=\{x\in\mathbb{R}^4:n^T x=0\}.
\]

The implementation constructs an orthonormal 3-row matrix \(P_n\) spanning \(H_n\). The stacked measurement matrix is \(A=[P_{n_1};\ldots;P_{n_k}]\).

The optimizer enumerates a deterministic projective grid of candidate normal directions (integer coordinates in [-2,2], normalized; antipodal directions are identified) and chooses the candidate minimizing the condition number of the augmented stacked matrix.

## Controlled test

Existing observer normals:

\[
n_1=(1,0,0,0),\qquad n_2=\frac{(1,0.1,0,0)}{\|(1,0.1,0,0)\|}.
\]

The existing pair is full rank but nearly parallel in its missing directions.

The grid search evaluates 272 distinct candidate directions and selects:

\[
n_3=(0,0,0,1).
\]

| Metric | Before | After adding observer |
|---|---:|---:|
| Rank | 4 | 4 |
| Condition number | 20.0748 | 1.72777 |
| Smallest singular value | 0.07045 | 1.00248 |

The condition number decreases by approximately 91.4%. The optimizer improves this deliberately near-dependent example; this is not a universal guarantee for arbitrary candidate grids or constraints.

For the fixed test point (1,2,3,4), adding measurement perturbation 10⁻⁶ to each of the nine scalar channels gives reconstruction error approximately 1.8455×10⁻⁶.

## Software checks

The standard-library deterministic runner passed **21/21** checks locally. Tests cover:
- normal normalization and invalid inputs;
- orthonormal observer basis construction;
- rank of single, parallel and nonparallel observer families;
- deterministic candidate enumeration;
- improvement of the near-parallel example;
- consistency of the reported condition number;
- exact and noisy reconstruction.

## Limits

1. Candidate search is a finite grid search, not a continuous global optimizer.
2. The selected observer depends on the allowed candidate set, the objective (condition number), and any practical constraints not yet modeled.
3. Singular values are estimated from eigenvalues of \(A^T A\) using Jacobi rotations. This squares the condition number and is not a direct SVD; severe conditioning needs validation against a trusted SVD implementation.
4. The observer is an ideal orthogonal projection. Real sensors may have anisotropic noise, unequal costs, calibration errors, occlusion, and restricted orientations.
5. This is a numerical design experiment, not a physical validation or a new theorem.

## Decision

The experiment supports a practical design principle within the declared model: choose the next observer by evaluating how its independent measurement directions change the conditioning of the complete system, rather than simply increasing observer count.

## Next gate

Add application constraints and weighted noise covariance; compare condition-number minimization with maximizing the smallest singular value; validate diagnostics against direct SVD; and test continuous optimization beyond the finite candidate grid.
