# Ω-GEOMETRY Observer v0.3 — continuous cuts and synchronized reconstruction

## Purpose
v0.3 adds segment-plane intersection interpolation and reconstruction from synchronized orthographic projections.

## Segment-plane intersection
For a segment a→b and plane with unit normal n and equation n·x=c, signed endpoint distances are d_a=n·a-c and d_b=n·b-c. If they have opposite signs, the crossing parameter is t=d_a/(d_a-d_b), and the intersection is a+t(b-a). Endpoint and coplanar-segment cases are separately labelled.

## Reconstruction
Synchronized XY and XZ views recover (x,y,z) by combining x,y from XY and z from XZ. The YZ view acts as an independent consistency check. This is valid only when all views refer to the same source point/sample. Unsynchronized silhouettes do not satisfy this assumption and are not claimed to uniquely reconstruct a shape.

## Projection ambiguity
The engine can produce a witness of non-injectivity for a single projection: two distinct 3D points with identical XY coordinates.

## Test result
16 deterministic tests cover interpolated crossings, endpoints, coplanar segments, no intersection, invalid input, point reconstruction, contradictory third view, synchronized helix reconstruction, and projection ambiguity.

## Limitations
- Curve input is piecewise-linear between samples; intersection interpolation is exact for that polyline, not for an unknown underlying analytic curve.
- Reconstruction uses synchronized coordinate projections, not arbitrary unpaired silhouettes.
- Two synchronized coordinate projections already determine a point in 3D; the third is a consistency check, not extra independent coordinates.
- This is 3D geometry. Four-dimensional projection and physical wave inference are not implemented.
- No automatic discovery of invariants across arbitrary transformations yet.

## Next gate
Add 4D-to-3D orthographic projection with synchronized reconstruction tests, then define explicit transformation maps across dimension and scale and audit invariants and information loss.
