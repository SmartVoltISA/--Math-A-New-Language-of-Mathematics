# Ω-ZERO Cross-Class Test 001

**Status:** finite deterministic consistency audit; 12/12 checks passed locally.

## Purpose

Compare selected classes in Ω-ZERO Registry v0.1. The test distinguishes genuine mathematical bridges from superficially similar uses of the word “zero”. It does not prove a universal zero operator or a common ontology.

## Executed cases

1. **Vector → norm:** the zero vector has zero Euclidean norm. The converse is valid for a norm, but not for an arbitrary seminorm.
2. **Metric vs pseudometric:** the Euclidean metric separates (1,0) and (1,2), while the projection pseudometric |x₁−y₁| assigns distance zero. This is a representation quotient, not equality of source points.
3. **Displacement vs path length:** the path (0,0) → (3,0) → (0,0) has zero endpoint displacement and length 6.
4. **Chain cycle as operator kernel:** the oriented triangle 1-chain is nonzero while its boundary is zero; it belongs to the kernel of the boundary operator.
5. **Operator kernel:** the nonzero vector (1,−1) maps to zero under T(x,y)=(x+y,2x+2y).
6. **Determinant vs zero matrix:** the nonzero matrix [[1,2],[2,4]] has determinant zero. Singularity is not the same as being the zero matrix.
7. **Cancellation vs absence:** 7+(−7)=0 although both contributions are nonzero.
8. **Measure zero vs empty:** a singleton in ℝ is nonempty and has Lebesgue measure zero.
9. **Projection loss:** distinct source points (4,1) and (4,99) have the same first-coordinate projection.
10. **Function root vs zero input:** f(5)=0 for f(x)=x−5 although the argument is not zero.
11. **Cycle closure vs empty path:** a nonempty closed path is not the empty path.
12. **Invertible vs singular maps:** an invertible linear map preserves nonzero status; a singular map may map a nonzero vector to zero.

## Interpretation

### Bridges supported by these examples

- A norm is an operator/observable that maps the zero vector to scalar zero.
- A pseudometric induced by projection can identify distinct source points in the observed representation.
- A closed path induces zero endpoint displacement, but not zero accumulated length.
- A nonzero cycle chain can lie in the kernel of a boundary operator.

These are standard mathematical relationships in the declared examples, not new Ω theorems.

### Non-equivalences retained

- Zero output ≠ zero input.
- Zero sum ≠ zero contributions.
- Zero determinant ≠ zero matrix.
- Zero displacement ≠ zero path length.
- Zero boundary ≠ zero chain.
- Zero pseudodistance ≠ equality of source points.
- Measure zero ≠ empty set.
- Closed path ≠ empty path.

## Limits

- The runner uses finite hand-constructed examples, not a proof over all spaces or operators.
- The singleton measure claim relies on standard Lebesgue measure on ℝ; the script checks nonemptiness, while the measure-zero fact is a mathematical premise, not numerically estimated.
- No physical interpretation or empirical claim is tested.
- No universal operator Z is established.
- A full cross-product over all 13 registry classes is not performed; only the 12 explicitly declared bridges/counterexamples are tested.

## Reproduction

Run with Python 3 and the standard library:

```text
python experiments/omega_zero_cross_class_test_001.py
```

Expected terminal summary: `TOTAL: 12/12` and `STATUS: FINITE_CROSS_CLASS_CONSISTENCY_ONLY`.

## Decision

**PASS for this finite consistency audit.** Keep the registry typed. Do not merge the 13 classes into one undifferentiated “zero”. Next research step: define typed morphisms between classes and test composition, information loss, and invariant preservation under explicitly stated assumptions.
