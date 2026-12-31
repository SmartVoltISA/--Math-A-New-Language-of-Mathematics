# Ω-ZERO Transformation Composition Audit 001

**Status:** executed finite deterministic audit  
**Date:** 2027-01-01  
**Runner:** `omega_zero_transformation_composition_001.py`

## Question

When zero-related structures pass through successive transformations, which properties survive, which distinctions are irreversibly lost, and how do zero sets compose?

## Definitions

For maps (f:X\to Y) and (g:Y\to Z), the inverse-image identity is

\[
(g\circ f)^{-1}(\{0_Z\})=f^{-1}(g^{-1}(\{0_Z\})).
\]

This is a standard set-theoretic identity. It does not identify the zero elements of different spaces; each codomain has its own declared zero target.

If (f) is non-injective, there are (x\ne y) with (f(x)=f(y)). For every later map (g), (g(f(x))=g(f(y))). Thus post-composition cannot recover distinctions already erased by (f). This statement concerns information in the representation, not necessarily all information in an external system.

An injective linear map has trivial kernel. A singular linear map may map a nonzero input to zero. An isometry preserves metric distances, including zero-distance identity.

## Executed checks

The runner contains 12 deterministic checks:

1. Injective affine mapping preserves distinction.
2. A mapped value can be zero even when its input is nonzero.
3. Projection is non-injective on the selected source space.
4. Post-composition cannot recover a distinction erased by projection.
5. Nested projections retain the earlier collapse.
6. The zero-set inverse-image composition identity holds on a finite domain.
7. A singular linear map maps a nonzero vector to zero.
8. The selected invertible map preserves nonzero status.
9. Deleting one term breaks a cancellation.
10. A closed loop has zero displacement while a concatenated tail has nonzero displacement.
11. Equality in the quotient representation does not imply equality of source points.
12. An isometry preserves distances and metric zero.

## Result

Local execution: **12/12 PASS**.

The finite examples support these scoped conclusions:

- Zero conditions compose through inverse images, with the typed codomain zero kept explicit.
- Injective transformations preserve distinction; non-injective transformations can erase it.
- Once two source states have the same image, deterministic post-composition cannot distinguish them.
- Cancellation can depend on the complete set of contributions.
- Zero displacement, zero path length, and path closure are different properties.
- Invertibility and isometry provide different preservation guarantees and must not be conflated.

## Limitations

- The runner checks finite examples, not every map or mathematical space.
- The composition identity is general mathematics, but the program only checks a finite instance.
- No single universal zero operator is derived.
- No physical mechanism, new theorem, or empirical law is established.
- A later Ω-ZERO registry should type the source space, codomain, map, zero target, equivalence relation and allowed transformations for every claim.

## Decision

**Accept as a finite consistency audit.** Keep the result as an extension; do not modify canonical Ω-Math v0.9 primitives.
