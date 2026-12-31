# Ω-GEOMETRY Observer v0.1 — projection and information-loss audit

## Purpose
Test the claim that one 3D object can present different 2D forms from different viewing planes. The prototype uses a circular helix and orthographic coordinate-plane projections.

## Mathematical object
\[
r(t)=(R\cos t, R\sin t, ht),\quad t\in[0,2\pi N].
\]
For nonzero pitch parameter \(h\):
- XY projection: a circle of radius \(R\), traversed repeatedly as the helix rises;
- XZ projection: \((R\cos t,ht)\), a cosine-like curve against the vertical coordinate;
- YZ projection: \((R\sin t,ht)\), a sine-like curve against the vertical coordinate.

The projections are not three different objects. They are coordinate projections of one parameterized spatial curve.

## Implemented
- Generate a sampled 3D helix.
- Project it onto XY, XZ, and YZ coordinate planes.
- Audit repeated projected sample points as a finite-sample indicator of information loss.
- Preserve shared sample indices so projections can be compared at corresponding parameter values.
- State why one projection does not uniquely recover the 3D source.

## Test result
13/13 deterministic tests pass, covering parameterization, circular radius, closure, vertical rise, variation in side projections, projection collisions, synchronized correspondence, and invalid-plane rejection.

## Important limitations
- A sampled collision audit is not a proof of continuous non-injectivity. A projection always discards one coordinate, but the projection restricted to a particular curve can still be injective; for a helix with nonzero pitch, XZ and YZ projections can retain the parameter through z.
- A 2D projection discards one coordinate. A single projection generally cannot uniquely reconstruct an arbitrary 3D object.
- Three orthogonal projections without point correspondence do not automatically guarantee unique reconstruction.
- This prototype handles coordinate-plane projections, not arbitrary camera projection, cross-sections, curved manifolds, 4D objects, or physical wave propagation.
- The XY image is a circle as a set for a full turn; the parameterized path may traverse it multiple times.

## Next stage
Add arbitrary plane bases and explicit cross-sections; then implement dimension/scale transformation records and test which invariants survive each transformation.
