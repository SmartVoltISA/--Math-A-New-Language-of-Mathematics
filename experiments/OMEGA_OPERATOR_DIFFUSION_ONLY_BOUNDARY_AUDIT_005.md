# Ω-Operator Diffusion-Only Boundary Audit 005

**Date:** 2027-01-01  
**Status:** Executed exploratory synthetic simulation; paired seed-level contrasts  
**Related:** Ω-Operator audits 001–004  
**Purpose:** Remove the bistable reaction term and test whether the boundary-feedback effect survives under diffusion alone.  
**Admission:** No physical-law, universal-boundary, or spontaneous-structure claim.

## 1. Why this test

Audit 004 used the local reaction term (x-x^3), which has stable states near +1 and −1. This term strongly supports persistent sign domains. Therefore, the previous boundary-persistence result could not isolate the contribution of boundary-conditioned coupling from the contribution of bistable local dynamics.

Audit 005 removes that reaction term completely. It also removes external forcing. The only state evolution is diffusion on a fixed periodic graph.

The test asks:

> If the only dynamics are diffusion, does reducing exchange specifically across the currently detected sign boundary preserve that boundary longer than matched-count shuffled damping or unrestricted diffusion?

This is a narrower and more discriminating test than Audit 004.

## 2. Model

Periodic grids:

| Dimension | Side | Nodes | Edges |
|---|---:|---:|---:|
| 2D | 8 | 64 | 128 |
| 3D | 4 | 64 | 192 |
| 4D | 3 | 81 | 324 |

Initial node states are independent samples (x_i(0)\sim N(0,0.15^2)). The initial sign boundary is the set of oriented grid edges whose endpoint states have opposite signs:

[
\partial_t=\{(i,j):x_i(t)x_j(t)<0\}.
]

For each edge, the flux is:

[
f_{ij}(t)=w_{ij}(t)(x_j(t)-x_i(t)).
]

The discrete diffusion update is:

[
x(t+1)=x(t)+0.04\frac{0.8}{2d}\operatorname{div}(f(t)).
]

The reaction term (x-x^3) is absent. External forcing is zero.

Three arms are compared:

1. **Aligned:** edges currently in the sign boundary receive weight (w_b); other edges receive 1.
2. **Shuffled:** the same number of edges receive weight (w_b), but edge locations are randomly selected at each step.
3. **None:** all edges receive weight 1.

Boundary weights tested: (w_b\in\{0,0.12,0.5,1\}).  
Each dimension × weight × arm cell uses 100 initial-state seeds and 500 steps. The same seed initializes the three arms for paired comparisons.

The update is synchronous: all edge fluxes are computed from the current state, then all node states are updated together.

## 3. Primary endpoint

Primary endpoint: fraction of graph edges that remain sign-boundary edges at step 500.

Secondary endpoints:

- Jaccard overlap between the initial and final sign-boundary edge sets;
- mean absolute node state;
- state variance;
- boundary fraction at steps 50, 100 and 250.

The shuffled control matches the number of damped edges at each step, but not their spatial arrangement or temporal continuity. It is therefore a matched-count control, not a fully topology-matched null.

## 4. Main results: boundary weight (w_b=0.12)

Mean final sign-boundary fraction over 100 seeds:

| Dimension | Aligned | Shuffled | No boundary |
|---|---:|---:|---:|
| 2D | 0.2948 | 0.0448 | 0.0277 |
| 3D | 0.3627 | 0.0034 | 0.0000 |
| 4D | 0.3939 | 0.0176 | 0.0027 |

Mean initial/final boundary Jaccard:

| Dimension | Aligned | Shuffled | No boundary |
|---|---:|---:|---:|
| 2D | 0.5459 | 0.0436 | 0.0265 |
| 3D | 0.6725 | 0.0035 | 0.0000 |
| 4D | 0.7380 | 0.0170 | 0.0020 |

The aligned boundary-conditioned arm retains more sign-boundary edges than either control in all three finite grid models.

## 5. Paired seed-level contrasts

For each dimension, compare the aligned arm against each control using paired differences across the same 100 initial-state seeds.

| Dimension | Contrast | Mean difference | Bootstrap 95% CI | Sign-flip p |
|---|---|---:|---:|---:|
| 2D | Aligned − shuffled | 0.2500 | [0.2333, 0.2664] | 0.00002 |
| 2D | Aligned − none | 0.2672 | [0.2508, 0.2830] | 0.00002 |
| 3D | Aligned − shuffled | 0.3593 | [0.3356, 0.3807] | 0.00002 |
| 3D | Aligned − none | 0.3627 | [0.3390, 0.3847] | 0.00002 |
| 4D | Aligned − shuffled | 0.3763 | [0.3483, 0.4025] | 0.00002 |
| 4D | Aligned − none | 0.3912 | [0.3636, 0.4163] | 0.00002 |

The reported p-value is the finite Monte Carlo sign-flip estimate using 50,000 random sign assignments with the +1 correction. The minimum attainable estimate is 1/50,001. Holm adjustment across these six contrasts remains below 0.00012.

These intervals quantify seed variation within this one specified model family. They do not quantify uncertainty across model structures, graph families, boundary definitions or physical systems.

## 6. Boundary-weight sweep

Mean final boundary fraction:

| Dimension | (w_b) | Aligned | Shuffled | None |
|---|---:|---:|---:|---:|
| 2D | 0.00 | 0.4959 | 0.0484 | 0.0277 |
| 2D | 0.12 | 0.2948 | 0.0448 | 0.0277 |
| 2D | 0.50 | 0.0703 | 0.0364 | 0.0277 |
| 2D | 1.00 | 0.0277 | 0.0277 | 0.0277 |
| 3D | 0.00 | 0.5006 | 0.0048 | 0.0000 |
| 3D | 0.12 | 0.3627 | 0.0034 | 0.0000 |
| 3D | 0.50 | 0.0101 | 0.0000 | 0.0000 |
| 3D | 1.00 | 0.0000 | 0.0000 | 0.0000 |
| 4D | 0.00 | 0.4998 | 0.0204 | 0.0027 |
| 4D | 0.12 | 0.3939 | 0.0176 | 0.0027 |
| 4D | 0.50 | 0.0280 | 0.0102 | 0.0027 |
| 4D | 1.00 | 0.0027 | 0.0027 | 0.0027 |

At (w_b=1), the aligned arm is exactly the unrestricted-diffusion rule. At (w_b=0), cross-boundary diffusion is blocked completely. The monotonic trend is consistent with the mechanism: lower cross-boundary conductance slows the homogenization of opposite-sign regions.

## 7. Time course at (w_b=0.12)

Mean boundary fraction:

| Dimension | Arm | Step 50 | Step 100 | Step 250 | Step 500 |
|---|---|---:|---:|---:|---:|
| 2D | Aligned | 0.4789 | 0.4641 | 0.4067 | 0.2948 |
| 2D | Shuffled | 0.3594 | 0.2416 | 0.1247 | 0.0448 |
| 2D | None | 0.2880 | 0.1881 | 0.0997 | 0.0277 |
| 3D | Aligned | 0.4948 | 0.4908 | 0.4647 | 0.3627 |
| 3D | Shuffled | 0.3968 | 0.2923 | 0.0898 | 0.0034 |
| 3D | None | 0.3353 | 0.2121 | 0.0325 | 0.0000 |
| 4D | Aligned | 0.4971 | 0.4959 | 0.4846 | 0.3939 |
| 4D | Shuffled | 0.4186 | 0.3201 | 0.0914 | 0.0176 |
| 4D | None | 0.3556 | 0.2221 | 0.0464 | 0.0027 |

## 8. Interpretation

The bistable reaction term is not necessary for the observed finite-horizon boundary-retention effect. Under pure diffusion, the state-derived boundary-conditioned conductance still slows the disappearance of sign boundaries relative to the two controls.

But this does **not** mean the boundary is an independent agent or a self-created membrane:

- The initial random field already contains positive/negative distinctions.
- The graph is specified in advance.
- The boundary is defined from the current state.
- The update rule explicitly lowers conductance on those detected boundary edges.
- The boundary is therefore functionally active because the model feeds its measured location back into the dynamics.

The mechanism is a state-dependent diffusion coefficient on a graph. It is mathematically transparent and useful, but not a new physical law.

The (w_b=0) case is especially important: it is a perfect insulating cut by construction. Its near-perfect persistence is not evidence of spontaneous self-organization; it is the expected result of disconnecting diffusion across the currently detected cut.

## 9. What has been falsified or narrowed

1. The claim that boundary retention in Audit 004 depends entirely on the bistable reaction term is not supported: retention remains when the reaction term is removed.
2. The stronger claim that the boundary persists without a boundary-specific mechanism is not supported: when (w_b=1), all three arms coincide.
3. The claim that any random damping is enough is not supported in this model: the aligned spatial placement outperforms matched-count shuffled damping.
4. A claim of universal boundary emergence remains untested and unsupported.

## 10. Limitations

- Only periodic regular grids were tested.
- Grid sizes differ across dimensions.
- The shuffled control matches the count of damped edges but not spatial correlations, endpoint-degree exposure or temporal persistence.
- The 100 seeds sample initial noise only; they do not sample alternative model structures.
- The finite horizon is 500 steps. Pure diffusion on a connected graph ultimately homogenizes for positive conductances; the observed effect is delayed homogenization, not permanent boundary stability.
- The boundary definition uses sign disagreement. Other definitions may yield different results.
- No physical measurements are involved.

## 11. Next falsification gates

1. Use irregular graphs with matched degree sequences.
2. Construct a spatially and degree-matched null that preserves the selected-edge endpoint degree distribution.
3. Test boundary definitions from sign, gradient and spectral partitions using the same primary endpoints.
4. Measure time-to-boundary-loss, not only the final boundary fraction.
5. Test noisy and delayed boundary detection.
6. Test whether the feedback rule remains useful when the state variable is vector-valued or when relation weights are signed.
7. Preregister the next confirmatory protocol before execution.

**Conclusion:** removing the bistable reaction term does not remove the boundary-retention effect in the tested finite models. The effect is explained by state-dependent suppression of cross-boundary diffusion. The result strengthens the mechanism-level understanding while narrowing the interpretation: we have demonstrated conditional boundary feedback, not autonomous boundary creation or a universal Ω-zero law.
