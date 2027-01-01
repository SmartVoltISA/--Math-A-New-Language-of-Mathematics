# Ω-Operator Multidimensional Boundary Simulation 003

**Date:** 2027-01-01  
**Status:** Executed exploratory synthetic simulations in 2D, 3D and 4D  
**Related:** Audits 001 and 002  
**Admission:** No physical-law or universal-boundary claim.

## 1. Question

Does the boundary-conditioned coupling effect from the 1D ring model persist when the same basic mechanism is placed on periodic grids in higher dimensions?

The purpose is a cross-dimensional robustness probe, not a claim that these discrete grids reproduce physical space.

## 2. Model

For each dimension (d\in\{2,3,4\}), construct a periodic grid with side length (s):

- 2D: (s=8), 64 vertices;
- 3D: (s=4), 64 vertices;
- 4D: (s=3), 81 vertices.

Each vertex has one positive-direction periodic edge per coordinate axis. Initial states form two opposing domains split by the first coordinate, with seeded Gaussian perturbation of standard deviation 0.12.

A localized external forcing of 0.8 is applied to a patch on the initially negative side. The state update is:

[
x_{t+1}=x_t+0.04\left(0.8\,\operatorname{div}(f_t)+(x_t-x_t^3)+u\right).
]

For each edge (e=(i,j)), the flux is:

[
f_e=w_e(x_j-x_i).
]

Three arms are compared:

1. **Aligned boundary:** if (x_ix_j<0), set (w_e=0.12); otherwise (w_e=1).
2. **Shuffled boundary:** damp the same number of edges as the current sign cut, but choose their locations randomly.
3. **No boundary:** set every (w_e=1).

The boundary is recomputed from the current state at each step in the aligned arm. Thus the detected interface directly changes the next diffusion update.

Each arm uses the same initial-noise seed. The simulation runs 500 steps and 100 seeds per arm and dimension.

## 3. Results

Mean results over 100 seeds:

| Dimension | Arm | Final sign-cut edges | Initial/final Jaccard | Mean state on initially negative half | Final state norm |
|---|---|---:|---:|---:|---:|
| 2D | Aligned | 12 | 0.1667 | 0.72669 | 8.66376 |
| 2D | Shuffled | 0 | 0 | 1.19712 | 8.93571 |
| 2D | None | 0 | 0 | 1.19712 | 8.93571 |
| 3D | Aligned | 40 | 0.5000 | −0.31483 | 7.36381 |
| 3D | Shuffled | 0 | 0 | 1.06687 | 8.35250 |
| 3D | None | 0 | 0 | 1.06687 | 8.35250 |
| 4D | Aligned | 54 | 1.0000 | −0.88620 | 7.63317 |
| 4D | Shuffled | 0 | 0 | −0.98704 | 8.90648 |
| 4D | None | 0 | 0 | −0.98704 | 8.90648 |

For the declared deterministic dynamics and these initial conditions, between-seed standard deviations were numerically negligible. This does not mean the result is generally deterministic; the seed variation is only initial noise under one fixed setup.

## 4. Interpretation

The aligned boundary rule preserved a nonempty sign interface in all three tested dimensions, while the shuffled and no-boundary controls lost the final sign interface under this forcing configuration.

The magnitude of the state effect differs by dimension. The final interface also differs: 2D retains 12 cut edges, 3D retains 40, and 4D retains 54.

This supports a narrow statement: **in these specified finite grid models, damping diffusion specifically across the currently detected sign boundary changes the evolution and can preserve a nonempty interface relative to the two controls.**

It does not show that a boundary spontaneously appears. The initial system already has two domains and therefore an initial boundary. Nor does it show that the effect is universal, physically realistic, or independent of grid size and forcing geometry.

## 5. Limitations

- Grid sizes differ across dimensions; this is not a controlled equal-size dimensional comparison.
- The boundary rule is explicitly designed to damp cross-boundary exchange, so interface preservation is partly built into the mechanism.
- The shuffled control matches the number of damped edges at each step, but not their spatial arrangement or temporal correlation.
- The reaction term, forcing patch and coupling constants are stylized.
- No independent empirical data are used.
- The model does not test a material membrane, physical energy, or a universal Ω-zero law.

## 6. Next tests

1. Match node counts and degree distributions across dimension where possible.
2. Sweep the cross-boundary coupling (w_b\) from 0 to 1.
3. Move the forcing patch and vary its size.
4. Compare a boundary derived from sign changes with a boundary derived independently from a field gradient or spectral partition.
5. Include boundary delays and boundary-update costs.
6. Test whether the boundary remains useful when the local reaction term is removed or replaced.

**Conclusion:** the boundary-conditioned operator has a repeatable effect in these 2D/3D/4D toy grids, but the mechanism is explicitly imposed. The open question is whether a boundary can be generated and maintained by a less prescriptive relational rule, against matched null controls.
