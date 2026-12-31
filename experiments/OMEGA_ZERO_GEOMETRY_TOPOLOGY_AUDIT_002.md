# Ω-ZERO v0.2 — Geometry, Topology and Transformation Audit

**Evidence class:** executed finite mathematical consistency audit.  
**Recorded result:** 17/17 checks passed.  
**Scope:** explicit finite examples; not a universal zero theory.

## Objective

Extend Ω-ZERO v0.1 to geometric and topological zero claims and examine which properties survive changes of representation. This audit follows the existing Ω-0 reference-space and typed-zero discipline. It does not change the Ω-Math core or add a primitive.

## Typed zero-set schema

For a declared map F:X→Y with designated zero 0_Y:

`Z_F = {x ∈ X | F(x) = 0_Y} = F⁻¹({0_Y})`.

The set depends on the map, codomain and domain. It is not a universal collection of all zeros.

## Executed checks

| # | Check | Result | Meaning |
|---:|---|---|---|
| 1 | Metric zero identity | PASS | Euclidean distance zero for equal points and positive for the tested unequal pair |
| 2 | Pseudometric zero on distinct points | PASS | Projection identifies distinct original points |
| 3 | Translation invariance | PASS | Common translation preserves displacement |
| 4 | Scaling | PASS | Squared distance scales by s² for s=3 |
| 5 | Singular projection | PASS | Nonzero vector can map to zero |
| 6 | Reflection | PASS | Signed area changes sign; unsigned area is preserved |
| 7 | Degenerate polygon | PASS | Collinear vertices give zero area |
| 8 | Zero displacement / nonzero path | PASS | Zero resultant coexists with positive path length (6) |
| 9 | Nonzero chain / zero boundary | PASS | Nonzero triangle 1-cycle has zero boundary |
| 10 | Cycle rank / cut size | PASS | Triangle cycle rank is 1; one-vertex cut size is 2 |
| 11 | Nonempty cycle / empty path | PASS | Closed three-vertex path is nonempty |
| 12 | Projection collapse | PASS | Projection identifies distinct points from a nonzero-area square |
| 13 | Invertible map | PASS | Tested determinant-one map preserves distinction |
| 14 | Zero determinant | PASS | Tested 2×2 matrix has determinant zero and is singular |
| 15 | Nonzero kernel input | PASS | Nonzero vector (1,−1) maps to zero under the tested linear map |
| 16 | Cancellation | PASS | Zero resultant coexists with positive total absolute contribution |
| 17 | Zero scaling | PASS | Zero map collapses distinct points and is not invertible |

Runner: `experiments/omega_zero_geometry_topology_audit_002.py`. It uses only the Python standard library. Run from repository root:

```bash
python experiments/omega_zero_geometry_topology_audit_002.py
```

## Main distinctions

### Metric and pseudometric

A metric d satisfies d(x,y)=0 iff x=y. A pseudometric may assign zero distance to distinct points. Pulling back a metric through a non-injective projection can produce this situation: d_π(x,y)=d_Y(π(x),π(y)). If π(x)=π(y) while x≠y, then d_π(x,y)=0. This is zero in the observed representation, not identity in the original space.

### Displacement and path

For an ordered path p₀,…,pₙ, resultant displacement is Δ=pₙ−p₀, while polygonal path length is L=Σ||pᵢ₊₁−pᵢ||. It is possible that Δ=0 while L>0. Zero resultant is not absence of movement or an empty path.

### Chain cycle and zero chain

For an oriented graph incidence/boundary map ∂₁, a chain c is a cycle when ∂₁c=0. This does not imply c=0. A nonzero chain can have zero boundary. The chain, its boundary and the empty chain are different objects.

### Cycle and cut

For a finite undirected graph, cycle rank is β₁=|E|−|V|+c(G), where c(G) is the number of connected components. A cut induced by a vertex subset counts edges crossing between the subset and its complement. For the triangle, cycle rank is 1 and the cut induced by one vertex has size 2. A cycle is not a cut.

### Transformation and invariance

- Translation preserves displacement.
- Invertible coordinate transformations preserve distinctness.
- Uniform nonzero scaling changes metric size but preserves zero/nonzero status.
- Reflection reverses orientation but preserves unsigned area.
- Non-injective projection may collapse distinctions and measures.
- Zero scaling collapses the space and is not an invertible coordinate change.

An invariance claim must name the object, transformation class and property being preserved.

## Result and decision

**17/17 finite checks passed.** The run supports the declared standard mathematical identities and counterexamples. It does not prove that all mathematical zeros have been classified or that one operator generates all zero types.

1. Retain the typed zero-set schema from v0.1.
2. Treat geometry, topology, projection, cancellation and closure as distinct typed cases.
3. Require invariance claims to name admissible transformations.
4. Do not promote a universal operator Z.
5. Next gate: integrate cases into a machine-readable registry and test it against Ω-Math's existing type/operator discipline.

## Limits

This audit does not cover all metric spaces, topologies, measure theory, curvature, homology, probability, logic or algebraic structures. Finite examples are not a completeness proof. The checks are deterministic examples, not randomized experiments or empirical physical measurements.

**Promotion:** no new primitive, theorem, universal law or physical claim.
