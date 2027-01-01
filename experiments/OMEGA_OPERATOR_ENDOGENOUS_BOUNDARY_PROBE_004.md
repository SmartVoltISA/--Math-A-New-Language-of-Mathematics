# Ω-Operator Endogenous Sign-Boundary Probe 004

**Date:** 2027-01-01  
**Status:** Executed exploratory synthetic simulation with random initial fields  
**Related:** Ω-Operator audits 001–003  
**Admission:** No claim of a universal law or physical boundary.

## 1. Research question

Can an active boundary be detected and maintained when the initial state contains no prescribed two-region partition?

This probe removes the hand-defined positive/negative halves and the external forcing used in Audit 003. The initial field is random around zero. The boundary is inferred at each step from sign-disagreement edges.

## 2. Model

Periodic grids:

| Dimension | Side length | Nodes | Edges |
|---|---:|---:|---:|
| 2D | 8 | 64 | 128 |
| 3D | 4 | 64 | 192 |
| 4D | 3 | 81 | 324 |

For each seed, initial node states are sampled independently from (N(0,0.15^2)). There is no prescribed partition and no external forcing.

At each time step, the boundary is the set of edges ((i,j)) for which (x_i x_j<0). Edge flux is:

[
f_{ij}=w_{ij}(x_j-x_i).
]

The state update is:

[
x_{t+1}=x_t+0.04\left(\frac{0.8}{2d}\operatorname{div}(f_t)+x_t-x_t^3\right).
]

Diffusion is normalized by the graph degree (2d), to avoid simply increasing total diffusion as dimension increases.

Three arms:

- **Aligned:** detected sign-boundary edges receive (w=0.12); other edges receive (w=1).
- **Shuffled:** the same number of edges is damped, but locations are randomly selected each step.
- **None:** every edge has (w=1).

Each arm uses 100 seeds and 500 steps.

## 3. Results

Mean results across 100 seeds:

| Dimension | Arm | Final sign-boundary edges | Fraction of all edges | Initial/final Jaccard | Mean absolute state |
|---|---|---:|---:|---:|---:|
| 2D | Aligned | 60.38 | 0.472 | 0.950 | 0.953 |
| 2D | Shuffled | 19.46 | 0.152 | 0.178 | 0.877 |
| 2D | None | 13.94 | 0.109 | 0.111 | 0.890 |
| 3D | Aligned | 94.72 | 0.493 | 0.985 | 0.951 |
| 3D | Shuffled | 23.54 | 0.123 | 0.142 | 0.900 |
| 3D | None | 6.28 | 0.033 | 0.033 | 0.967 |
| 4D | Aligned | 161.04 | 0.497 | 0.993 | 0.951 |
| 4D | Shuffled | 42.38 | 0.131 | 0.147 | 0.896 |
| 4D | None | 8.46 | 0.026 | 0.026 | 0.971 |

## 4. Interpretation

The aligned-boundary arm preserves a much larger fraction of sign-disagreement edges than either control in all three dimensions. The final boundary also has high overlap with the initial random sign boundary.

The model therefore demonstrates a specific feedback mechanism:

1. random initial state differences produce a sign boundary;
2. the detected boundary changes cross-boundary coupling;
3. reduced cross-boundary diffusion inhibits domain merging;
4. the boundary remains more persistent than under shuffled or unrestricted coupling.

This is **not** spontaneous boundary creation from a perfectly uniform or structureless state. The random initial field already contains distinctions, and the graph is already specified. The boundary is emergent relative to the absence of a prescribed partition, but its preservation is directly built into the update rule.

The result is consistent with a standard bistable reaction-diffusion model plus state-dependent coupling. It does not establish a new physical mechanism or a universal Ω-zero law.

## 5. Important caveats

- The aligned rule explicitly suppresses diffusion at the detected boundary; persistence is therefore an intended feedback consequence.
- The shuffled control matches the number of damped edges, but not their geometry or temporal continuity.
- Grid sizes and topologies differ; degree-normalized diffusion reduces one confound but does not make all dimensional comparisons equivalent.
- The reaction term (x-x^3) has stable states near (+1) and (-1); this favors domain formation.
- No physical data are used.

## 6. Next tests

1. Remove or vary the bistable reaction term.
2. Sweep the boundary coupling (w_b) from 0 to 1.
3. Replace sign boundaries with gradient, spectral and independently measured boundaries.
4. Add delayed and noisy boundary detection.
5. Compare matched controls that preserve spatial correlation, not only the number of damped edges.
6. Test on irregular graphs with matched degree distributions.

**Conclusion:** a boundary derived from random state distinctions can become functionally active and persist in this model when it gates cross-boundary exchange. The evidence supports a model-specific feedback mechanism, not a universal boundary principle.
