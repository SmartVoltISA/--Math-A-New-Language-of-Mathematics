# Ω-GEOMETRY Observer v0.5 — 4D rotations and invariant audit

## Purpose
Test how a four-dimensional object's 3D projection changes under intrinsic 4D rotations, while auditing properties that should remain invariant.

## Implemented
- Plane rotations in any selected pair of coordinate axes (six coordinate planes).
- Inverse rotation using the negative angle.
- A 4D test curve: (cos t, sin t, cos 2t, sin 2t).
- Norm-squared and pairwise-distance preservation checks.
- XYZ projection displacement measurement.
- Local, middle, and global parameter windows for the sampled 4D curve.

## Mathematical basis
A coordinate-plane rotation is an orthogonal transformation. It preserves Euclidean norm and pairwise distances in 4D. A coordinate projection may change because it omits one coordinate; this change does not imply that intrinsic 4D geometry changed.

## Test result
16/16 deterministic tests passed locally. The tests cover norm preservation, identity and inverse rotations, coordinate changes, curve invariants, projection changes, scale windows, and invalid-input rejection.

## Limitations
- Only coordinate-plane rotations are implemented; arbitrary compositions can be built from them, but no general matrix input API is included.
- Local/middle/global are parameter windows, not physical scale transformations.
- The projection comparison uses XYZ only; it does not infer a physical observer.
- The finite test curve is a mathematical object, not a physical model.
- Invariants are checked numerically within tolerance.

## Next gate
Add arbitrary orthogonal 4D transformation matrices, test determinant/orientation and invariant preservation, then compare multiple 3D observers and assess reconstruction ambiguity after rotations.
