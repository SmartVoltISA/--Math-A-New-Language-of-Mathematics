# Ω-0 Invariance Check 001 — Origin, Scaling, Reflection and Projection

**Status:** Executed finite mathematical check  
**Date:** 2026-12-03  
**Related:** `O_ZERO_REFERENCE_SPACE_AND_DIMENSION_v1.0.md`, `O_ZERO_INVARIANTS_AND_DIMENSION_v1.0.md`  
**Scope:** Exact finite examples. This is not an empirical physical experiment and does not establish a universal law.

## 1. Preregistered checks

Before calculating, the following expected relations were fixed:

1. Translating every point by the same vector preserves each segment displacement.
2. A nonzero displacement and its inverse sum to zero, while the traveled path length remains positive.
3. An invertible uniform scaling preserves zero net displacement while scaling length by the scale factor and area by its square in 2D.
4. A reflection preserves lengths and unsigned area but reverses orientation.
5. A projection from 2D to 1D may collapse area and identify distinct points, without changing the original 2D object.

## 2. Scalar and vector cancellation

Scalar path:

`+5 + (-5)=0`

Total traveled length:

`|5|+|-5|=10`.

Vector checks:

`(5,0)+(-5,0)=(0,0)`

but:

`(5,0)+(-5,5)=(0,5)`.

**Result:** PASS. Scalar cancellation and vector cancellation depend on the declared components and do not by themselves encode path length.

## 3. Translation of origin

Square vertices in order:

`(0,0) → (5,0) → (5,5) → (0,5) → (0,0)`.

Apply common translation:

`t=(11,-7)`.

For every segment (i), the check evaluated:

`[(p_(i+1)+t)-(p_i+t)] - [p_(i+1)-p_i]`.

All four differences were exactly:

`(0,0)`.

**Result:** PASS. Segment displacements are unchanged by a common translation of origin.

## 4. Original square

For side (s=5):

- perimeter = 20;
- area = 25;
- net displacement of the closed traversal = (0,0).

**Result:** PASS. A zero net displacement coexists with nonzero path length and nonzero area.

## 5. Uniform scaling

Apply:

`A = [[2,0],[0,2]]`.

Then:

- determinant = 4;
- perimeter = 40;
- area = 100;
- net displacement remains (0,0).

**Result:** PASS. Zero closure is preserved, while metric length and area change according to the scale.

## 6. Reflection

Apply:

`R = [[-1,0],[0,1]]`.

Then:

- determinant = -1;
- perimeter = 20;
- unsigned area = 25;
- orientation reverses.

**Result:** PASS. Unsigned geometric size is preserved, but orientation is not.

## 7. Projection from 2D to 1D

Apply:

`π(x,y)=x`.

The ordered square boundary maps to:

`0 → 5 → 5 → 0 → 0`.

The projected traversal has one-dimensional total variation 10, while the original perimeter is 20. The projected area is zero because the image lies in a one-dimensional space.

Distinct original points, such as `(0,0)` and `(0,5)`, map to the same projected point `0`.

**Result:** PASS. Projection loses distinctions and collapses area. It does not change the original square; it changes the represented information.

## 8. Consolidated result

| Check | Expected | Observed | Status |
|---|---|---|---|
| Common origin translation | Segment displacements unchanged | All four differences zero | PASS |
| Opposite scalar path | Zero resultant, positive path length | 0 and 10 | PASS |
| Vector cancellation | Depends on direction/components | (0,0) vs (0,5) | PASS |
| Uniform scale by 2 | Length ×2, area ×4 | 40, 100 | PASS |
| Reflection | Length/unsigned area preserved; orientation reversed | 20, 25, determinant −1 | PASS |
| 2D→1D projection | Information and area may collapse | Distinct points identified; area zero | PASS |

## 9. What this check establishes

Within these declared Euclidean examples, the expected transformation laws hold.

It demonstrates that:
- zero resultant does not determine path length;
- zero displacement does not determine area;
- origin translation differs from projection;
- scaling and reflection preserve different properties;
- a projection can create an observed zero or collapse without making the original structure zero.

## 10. What this check does not establish

It does not establish:
- a universal identity between zero, cycle and circle;
- that all zeroes are closure conditions;
- that all closed paths enclose a region;
- a new law of geometry or physics;
- that Ω-0 adds explanatory power beyond standard affine, vector, metric and projection mathematics.

The calculations are exact checks of standard mathematical consequences, not evidence of a new physical law.

## 11. Next gate

The next useful test is not to repeat these examples. It is to compare a relational graph cycle with:
1. a graph cut induced by a partition;
2. a chain-complex cycle under an explicit boundary operator;
3. a dynamical feedback loop with a declared state-transition rule.

The bridge between these structures must be constructed explicitly. Similar vocabulary is not enough.

**Evidence class:** Executed / finite mathematical consistency check.  
**Outcome:** All six preregistered checks passed.  
**Promotion:** No promotion to theorem or physical law.
