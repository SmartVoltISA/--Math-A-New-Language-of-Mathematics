# Ω-Operator Covariance and Boundary-Threshold Audit 002

**Date:** 2027-01-01  
**Status:** Executed finite coordinate audit + exploratory parameter-sensitivity simulation  
**Related:** `experiments/OMEGA_OPERATOR_MATRIX_DYNAMIC_BOUNDARY_AUDIT_001.md`  
**Admission:** No change to Ω-Math primitives, operator registry, parser, runtime or physical theory.

## 1. Questions

1. Does the block operator preserve its spectrum and rank under a general invertible, non-orthogonal coordinate change?
2. Is the boundary-feedback result robust to changing the operational definition of the boundary?
3. Does a delayed boundary signal behave differently from an instantaneous one?

## 2. Non-orthogonal coordinate change

For an invertible change of basis (S), the same linear operator is represented by the similarity transform:

[
O'=S^{-1}OS.
]

A diagonal, non-orthogonal, invertible scaling was applied to the combined node/edge state space. The scaling factors ranged geometrically from 0.4 to 2.5.

| Grid | rank(O) | rank(O') | Maximum spectral difference | dim ker(O) |
|---|---:|---:|---:|---:|
| 2D | 16 | 16 | (3.55\times10^{-15}) | 11 |
| 3D | 52 | 52 | (1.47\times10^{-14}) | 56 |
| 4D | 160 | 160 | (1.33\times10^{-14}) | 245 |

The tested invertible basis change preserves rank, nullity and spectrum to floating-point precision. Unlike an orthogonal basis change, the represented matrix need not remain symmetric in the ordinary Euclidean matrix inner product; the similarity relation is the relevant operator equivalence.

A non-injective projection is different. For example, (pi(x,y)=x) maps the nonzero vector ((0,1)) to zero. This is loss of a distinction, not a coordinate change of the same object. The Ω-0 reference-space rules therefore remain necessary.

## 3. Boundary-definition sensitivity

The 1D ring model from Audit 001 was reused: 80 vertices, two initial opposing domains, the same bistable reaction-diffusion update, forcing on vertices 45–64, 800 steps, and 100 initial-noise seeds.

The boundary-conditioned coupling was varied by defining the active edge set in different ways:

- **Sign cut:** endpoints have opposite signs.
- **Gradient cut:** absolute state difference across an edge exceeds threshold (	heta).
- **Lagged sign cut:** the previous step's sign boundary controls the current step's cross-boundary coupling.

The coupling weight on selected boundary edges remained 0.12; all other edges had weight 1.

### Gradient threshold sweep

| Threshold (	heta) | Mean final sign-boundary edges | Mean right-half state | Mean selected gradient edges |
|---:|---:|---:|---:|
| 0.2 | 4.00 | 0.14565 | 4.00 |
| 0.5 | 4.00 | 0.14565 | 4.00 |
| 0.8 | 4.00 | 0.14565 | 4.00 |
| 1.2 | 4.00 | 0.14565 | 4.00 |
| 1.5 | 4.00 | 0.37030 | 2.00 |
| 1.6 | 3.98 | 0.37161 | 1.99 |
| 1.7 | 3.88 | 0.37863 | 1.91 |
| 1.8 | 2.00 | 0.50245 | 0.89 |
| 1.9 | 2.00 | 0.51755 | 0.00 |
| 2.2 | 2.00 | 0.51755 | 0.00 |

The result changes sharply around the threshold range 1.5–1.9. For thresholds at or below 1.2, the selected gradient cut produces the same mean outcome as the sign-cut arm in this model. At 1.9 and 2.2, no edges remain selected at the final state and the outcome approaches the no-boundary control.

### Matched boundary-rule comparison

| Rule | Final sign-boundary edges | Initial/final Jaccard | Mean right-half state |
|---|---:|---:|---:|
| Instantaneous sign cut | 4.00 | 0.500 | 0.14565 |
| Lagged sign cut | 4.00 | 0.500 | 0.14565 |
| Gradient cut, (	heta=1.5) | 4.00 | 0.500 | 0.37030 |
| Gradient cut, (	heta=1.9) | 2.00 | 0.333 | 0.51755 |
| Shuffled boundary control | 2.00 | 0.333 | 0.51588 |
| No-boundary control | 2.00 | 0.333 | 0.51755 |

## 4. Interpretation

1. The coordinate result supports ordinary similarity covariance under the tested invertible changes of basis.
2. The boundary-feedback effect is not independent of the operational boundary definition. A threshold can select a materially different set of edges and change the outcome.
3. The one-step lagged sign boundary matches the instantaneous sign-boundary outcome for this parameterization; no distinct delay effect was detected here.
4. A boundary rule that selects no edges is behaviorally equivalent to the no-boundary arm in this implementation.

This is evidence of model sensitivity and a useful falsification result. It is not evidence for a universal boundary mechanism. The abrupt threshold response may be a property of this particular bistable ring, forcing geometry and coupling parameter.

## 5. Status

**Supported within the tested finite model:**
- invertible non-orthogonal basis change preserves the operator's spectrum, rank and nullity;
- non-injective projection can collapse a nonzero vector to zero;
- the synthetic boundary-feedback outcome depends strongly on the boundary threshold;
- one-step lag did not alter the reported outcome in this specific setup.

**Not established:**
- coordinate invariance under arbitrary maps;
- robustness across graph topologies, dimensions or physical systems;
- a universal threshold for boundary formation;
- spontaneous boundary emergence;
- a universal Ω-zero law.

## 6. Next falsification gates

1. Replace the ring with 2D and 3D graphs while preserving comparable degree distributions.
2. Sweep the cross-boundary coupling coefficient jointly with the gradient threshold.
3. Add a delayed boundary with delays greater than one step.
4. Compare state-derived boundaries against independently measured boundaries.
5. Test whether the boundary effect survives changes in the local reaction law and forcing location.
6. Use preregistered primary endpoints and report all parameter regions, including null and adverse outcomes.

**Conclusion:** operator equivalence under invertible coordinate changes is robust in the tested matrices; boundary feedback is much more conditional. The boundary definition itself is part of the model and must be treated as an explicit operator/measurement choice, not as an unquestioned universal object.
