# Ω-GEOMETRY Observer v0.2 — arbitrary planes and scale windows

## Purpose
Extend v0.1 beyond coordinate planes. Construct an orthonormal basis for an arbitrary plane, project a sampled 3D curve into it, sample points lying on planes, and compare parameter windows labelled local/middle/global.

## Projection
For plane normal n, origin o, and orthonormal in-plane basis u,v:
P(p)=((p-o)·u,(p-o)·v).
The plane basis is constructed numerically from the normal and an optional preferred in-plane direction.

## Sections
The current section operation selects sampled source points whose signed distance from the plane is within an explicit tolerance. It does not yet interpolate between curve samples.

## Scale windows
Local/middle/global are parameter fractions of the sampled curve. They are not physical length scales or universal scale transformations.

## Test result
16/16 deterministic tests pass: helix generation; basis normalization and orthogonality; coordinate-plane agreement; tilted projection; collision audit; plane membership; parallel offset; transverse intersection; three parameter windows; and invalid-input rejection.

## Limitations
- Sections are sampled-point intersections, not continuous segment-plane intersection reconstruction.
- Projection collision checks are finite-sample checks, not continuous injectivity proofs.
- Scale windows are parameter windows, not spatial coarse-graining or physical scales.
- No 4D geometry or inverse reconstruction.
- Orthographic linear projections only; no perspective camera model.
- Floating-point tolerances must be interpreted relative to units and data scale.

## Next gate
Implement segment-plane intersection interpolation, scale-aware normalization, 4D hyperplane projection, and reconstruction tests with known injective/non-injective examples.
