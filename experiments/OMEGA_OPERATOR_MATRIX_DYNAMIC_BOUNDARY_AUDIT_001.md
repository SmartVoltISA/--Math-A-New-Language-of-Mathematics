# Ω-Operator Matrix and Dynamic Boundary Audit 001

**Date:** 2027-01-01  
**Status:** Executed finite mathematical audit + exploratory synthetic simulation  
**Scope:** Incidence/block operator, kernel structure, orthogonal basis change, coarse aggregation, and boundary-conditioned dynamics.  
**Admission:** No change to Ω-Math primitives, operator registry, parser, runtime, or physical theory.

## 1. Research question

Can a common operator representation describe node states and relational flows, and can a boundary derived from state differences become functionally active in the evolution of the system?

This record extends, but does not replace, the existing Ω-0 boundary and reference documents. In particular, it retains the distinctions already established in:

- `extensions/O_ZERO_BOUNDARY_REFERENCE_PRINCIPLE_v1.2.md`
- `extensions/O_ZERO_REFERENCE_SPACE_AND_DIMENSION_v1.0.md`
- `extensions/O_ZERO_INVARIANTS_AND_DIMENSION_v1.0.md`
- `experiments/O_ZERO_BRIDGE_INVESTIGATION_001.md`

## 2. Typed graph operator

Let an oriented finite graph have (n) vertices and (m) edges. Let (B\in\mathbb R^{m\times n}) be its oriented incidence matrix. For an edge (e=(i,j)), the corresponding row has (-1) at (i), (+1) at (j), and zero elsewhere.

For a vertex state (x\in\mathbb R^n):

`Bx` gives the edge-wise state differences.

For an edge flow (f\in\mathbb R^m):

`B^T f` gives the signed net flow at vertices, under the declared orientation convention.

Define the symmetric block operator:

[
\mathbb O=
\begin{pmatrix}
0&B^T\\
B&0
\end{pmatrix},
\qquad
\mathbb O
\begin{pmatrix}x\\f\end{pmatrix}
=
\begin{pmatrix}B^Tf\\Bx\end{pmatrix}.
]

This is a finite-dimensional graph operator construction. It is not asserted to be a universal operator of nature.

## 3. Kernel decomposition

The block equation `O(x,f)=0` is equivalent to:

[
Bx=0,\qquad B^Tf=0.
]

For a connected graph:

- `ker(B)` is one-dimensional and consists of constant vertex states;
- `ker(B^T)` is the graph's cycle-flow space, with dimension (m-n+1).

Therefore:

[
\dim\ker(\mathbb O)=1+(m-n+1)=m-n+2.
]

The two summands are distinct typed mechanisms:

1. **Constant-state mode:** no edge detects a difference between connected vertex states.
2. **Cycle-flow mode:** nonzero edge flows can have zero net incidence at every vertex.

A zero output therefore does not imply a zero input. This is a kernel statement, not a claim that every element of the kernel is physically active or energetically nonzero.

## 4. Executed 2D / 3D / 4D finite audit

Periodic grids with side length 3 were built in each dimension. Each vertex has one positive-direction periodic edge per coordinate axis.

| Grid | Vertices (n) | Edges (m) | rank(B) | rank(O) | dim ker(O) | Cycle-space dimension |
|---|---:|---:|---:|---:|---:|---:|
| 2D | 9 | 18 | 8 | 16 | 11 | 10 |
| 3D | 27 | 81 | 26 | 52 | 56 | 55 |
| 4D | 81 | 324 | 80 | 160 | 245 | 244 |

All observed ranks and nullities matched the connected-graph identities.

## 5. Coordinate/basis test

For each symmetric block operator, an orthogonal basis change was applied:

[
\mathbb O'=T^T\mathbb O T,
\]

where (T=\operatorname{diag}(Q,I_m)) and (Q) is an independently generated orthogonal matrix on the vertex sector.

The maximum absolute difference between sorted eigenvalue lists was:

| Grid | Maximum spectral difference |
|---|---:|
| 2D | (1.78\times10^{-15}) |
| 3D | (4.00\times10^{-15}) |
| 4D | (1.42\times10^{-14}) |

Rank was also preserved in all three cases.

**Interpretation:** the tested orthogonal change of basis changes the matrix representation but preserves its spectrum and rank to floating-point precision. This is a standard similarity/congruence invariance for the declared symmetric operator, not evidence of invariance under arbitrary physical deformation or arbitrary non-invertible projection.

## 6. Coarse-scale aggregation

A coarse Laplacian was formed by Galerkin aggregation:

[
L=B^TB,\qquad L_c=P^TLP,
]

where (P) groups vertices according to the parity of their first coordinate.

The coarse Laplacian retained one constant zero mode in each tested dimension. This does **not** show that all fine-scale kernel information is preserved. Aggregation can remove distinctions and cycle modes; the coarse model is a reduced representation, not an invertible coordinate change.

## 7. Exploratory dynamic-boundary simulation

A separate synthetic one-dimensional ring model tested whether a state-derived boundary can affect subsequent dynamics.

### Model

- 80 vertices on a periodic ring;
- initial field: two opposing domains, with seeded Gaussian perturbations;
- boundary: ring edges whose endpoint states have opposite signs;
- local bistable reaction term: (x-x^3);
- diffusion coefficient: 0.8;
- time step: 0.04;
- cross-boundary coupling weight: 0.12;
- fixed external forcing of 0.8 on vertices 45–64;
- 800 update steps;
- 100 initial-noise seeds.

At every step the boundary is recomputed from the current state. In the **aligned-boundary arm**, diffusion across those detected boundary edges is reduced. Two controls were used:

- **Shuffled boundary:** the same number of edges is damped, but their locations are randomly selected each step;
- **No boundary:** all edges retain full coupling.

Thus the boundary is not merely measured after the fact: its current location enters the update rule. This is a deliberately simple feedback model.

### Mean results across 100 seeds

| Metric | Aligned boundary | Shuffled boundary | No boundary |
|---|---:|---:|---:|
| Final boundary edges | 4.00 | 2.00 | 2.00 |
| Initial/final boundary Jaccard | 0.500 | 0.333 | 0.333 |
| Steps where boundary set changed | 8.88 | 17.63 | 15.74 |
| Mean state on driven region | 1.2701 | 1.2707 | 1.2706 |
| Mean state on right half | 0.1457 | 0.5159 | 0.5175 |
| Final state norm | 9.5429 | 9.3778 | 9.3743 |

The aligned-boundary rule produced a more persistent and more numerous sign-disagreement interface in this specific model, and substantially changed the state on the right half relative to both controls.

### Interpretation and limits

This demonstrates **functional sensitivity** of this toy model to a boundary-conditioned coupling rule. It does not demonstrate spontaneous boundary creation from a structureless substrate, a universal self-organization law, or a physical membrane mechanism.

The 100 seeds vary initial noise, but all runs share the same graph, equations, forcing geometry and parameter values. They are not 100 independent physical systems. The result is exploratory and model-specific; a confirmatory study needs parameter sweeps, alternative boundary definitions, matched controls, and preregistered endpoints.

## 8. Status

**Executed / supported within the declared finite models:**

1. The block operator has the stated kernel decomposition for the tested connected graphs.
2. The 2D, 3D and 4D periodic-grid ranks and nullities match the graph identities.
3. The tested orthogonal basis changes preserve rank and spectrum to numerical precision.
4. Coarse aggregation retains the constant zero mode but is not claimed to preserve all fine-scale information.
5. In the specified synthetic ring model, boundary-conditioned coupling changes subsequent dynamics relative to shuffled-boundary and no-boundary controls.

**Not established:**

- a universal Ω-zero formula;
- a universal boundary operator shared by all mathematical or physical systems;
- spontaneous emergence of boundaries without an initial structural distinction;
- physical validity of the toy dynamics;
- preservation of every zero mode under coarse-graining;
- a new primitive in the Ω-Math language.

## 9. Reproduction

From the repository root:

```bash
python experiments/omega_operator_matrix_dynamic_boundary_audit_001.py
```

Requirement: NumPy. The script prints machine-readable JSON and asserts the matrix identities and finite audit checks.

## 10. Next falsification gates

1. Vary grid topology while keeping node/edge counts comparable.
2. Compare orthogonal basis changes with non-orthogonal invertible changes and non-injective projections, transforming metric/inner-product data consistently.
3. Compare coarse operators that preserve selected modes against naive aggregation.
4. Sweep cross-boundary coupling, forcing strength and reaction parameters.
5. Compare state-derived boundaries with independently prescribed, shuffled and delayed boundaries.
6. Test whether boundary feedback remains useful when the boundary definition is changed (sign cut, gradient threshold, spectral partition).
7. Preregister primary outcomes before the next confirmatory run.

**Conclusion:** a common block-operator representation is mathematically useful for separating vertex-state differences from cycle-flow null modes. A state-derived boundary can be made dynamically active in a declared model. The next question is not whether this one toy model works, but which properties survive changes of graph, boundary definition, scale and dynamics.
