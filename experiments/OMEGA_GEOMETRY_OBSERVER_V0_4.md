# Ω-GEOMETRY Observer v0.4 — 4D-to-3D projections

## Purpose
Introduce four-dimensional point representations, orthographic coordinate projections into 3D, projection onto arbitrary 3D hyperplanes in 4D, and synchronized reconstruction checks.

## Coordinate projections
For p=(x,y,z,w):
- XYZ=(x,y,z), dropping w;
- XYW=(x,y,w), dropping z;
- XZW=(x,z,w), dropping y;
- YZW=(y,z,w), dropping x.

One 3D projection cannot recover the omitted coordinate. Synchronized coordinate views can reconstruct the point; redundant views provide consistency checks. Synchronization is a required assumption.

## Arbitrary hyperplane projection
A 3D hyperplane in 4D is defined by a nonzero normal vector and an origin. The engine constructs an orthonormal basis with Gram-Schmidt and returns three coordinates in that basis.

## Test object
The 4D curve (cos t, sin t, cos 2t, sin 2t) lies on the 3-sphere of radius sqrt(2), because the sum of its four squared coordinates is 2.

## Test result
15/15 deterministic tests passed locally: coordinate projections, synchronized reconstruction, inconsistent-view detection, omitted-coordinate ambiguity, 4D curve invariant, axis-aligned and tilted hyperplane projections, and invalid-input handling.

## Limitations
- The prototype handles points and sampled curves, not arbitrary 4D solids or manifolds.
- Coordinate-view reconstruction assumes exact sample correspondence across views.
- Projection onto a hyperplane is orthographic; no perspective model.
- The 4D curve is a mathematical test object, not a physical claim.
- No automatic dimension inference or physical interpretation is attempted.

## Next gate
Test transformations and invariants across 4D rotations, compare projections before and after rotations, and add scale-window analysis for 4D curves.
