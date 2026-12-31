# Ω-GEOMETRY Observer v1.1 — adaptive sequential observation

## Objective

Version 1.0 selected one additional observer for a fixed configuration. Version 1.1 turns this into a repeatable adaptive loop: assess the current system, search for a useful new direction, add it only when it improves the objective, and stop at a target or resource limit.

## Model

Each observer is an orthogonal projection onto a 3D hyperplane in \(\mathbb{R}^4\), specified by a unit normal \(n\). The combined measurement matrix is the vertical stack of the observer matrices.

The adaptive selector enumerates a deterministic finite grid of normalized integer normals. At each step it evaluates every candidate not equivalent to an existing normal and selects the one minimizing the combined condition number. Ties are broken by maximizing the smallest singular value, then lexicographically by the normal.

## Stopping conditions

The loop stops when one of these conditions is met:
- the condition number is at or below the declared target;
- the maximum observer budget is reached;
- no distinct candidate improves the condition number by at least the required relative gain.

Every accepted step records observer count, rank, condition number, smallest singular value, selected normal, and relative gain.

## Controlled result

Starting normals:

\[
n_1=(1,0,0,0),\qquad
n_2=\frac{(1,0.1,0,0)}{\|(1,0.1,0,0)\|}.
\]

With grid radius 2, maximum 4 observers, and target condition number 2.0:

| Step | Observer count | Rank | Condition number | Smallest singular value |
|---:|---:|---:|---:|---:|
| 0 | 2 | 4 | 20.0748 | 0.07045 |
| 1 | 3 | 4 | 1.72777 | 1.00248 |

The selected normal is \((0,0,0,1)\). The target is reached after one addition, so the loop stops without using the remaining budget.

The deterministic standard-library test suite passed **22/22** checks locally. Exact and perturbed reconstruction were checked on a finite test point.

## Limits

1. The search is greedy and finite-grid based. It does not guarantee a globally optimal continuous observer configuration.
2. The objective is the unweighted condition number. Real systems may require noise covariance, measurement costs, sensor constraints, or a different objective.
3. Singular values are estimated from eigenvalues of \(A^TA\), which squares the condition number. Severe ill-conditioning should be validated using direct SVD.
4. The hyperplane observers are ideal mathematical projections, not calibrated physical sensors.
5. The test suite is a finite software check, not a mathematical proof or physical validation.

## Decision

The prototype now performs adaptive observer selection rather than a one-shot recommendation. Its useful output is not only a chosen direction but also a trace explaining why the system stopped and how each accepted observer changed the stability metrics.

## Next gate

Introduce weighted noise covariance and sensor costs; compare condition-number minimization with maximizing the smallest singular value; validate against direct SVD; and test whether greedy choices remain effective under restricted candidate regions.
