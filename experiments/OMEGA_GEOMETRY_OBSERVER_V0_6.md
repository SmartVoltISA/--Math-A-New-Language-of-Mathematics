# Ω-GEOMETRY Observer v0.6 — orthogonal transforms and observer identifiability

## Purpose

Extend v0.5 from individual coordinate-plane rotations to arbitrary compositions represented by orthogonal 4×4 matrices. Separate intrinsic geometric preservation from observer-dependent projection and sampled information loss.

## Implemented

- Validation of 4×4 orthogonal matrices using QᵀQ = I.
- Construction and composition of rotations in coordinate planes.
- Matrix application, transpose inverse, and determinant/orientation audit.
- Norm-squared and all-pairs distance preservation checks.
- Recovery audit applying Qᵀ after Q.
- Three-coordinate observers selected from the four available axes.
- Detection of distinct sampled 4D points that collide under a 3D projection.
- Order-independent one-to-one matching of full 4D point sets when the transformation matrix is known.
- Separate observer signatures and local/middle/global parameter windows.

## Mathematical results

For an orthogonal matrix Q, QᵀQ = I. Therefore Q preserves the Euclidean inner product, norms and pairwise distances. Its determinant is either +1 or −1. Compositions of the plane rotations constructed here have determinant +1 and preserve orientation.

The inverse is Q⁻¹ = Qᵀ. The recovery audit checks numerical reconstruction after applying Q and then Qᵀ.

A projection from 4D to 3D is generally non-injective: distinct 4D points can have the same observed coordinates. A collision in the finite sample proves information loss for that observer on that sample. Absence of collisions in a finite sample does not prove global injectivity. When the full 4D point set and its orthogonal transform are known, a one-to-one tolerance-based correspondence test can determine whether the candidate point set is the transformed source, independent of point ordering.

## Test result

23/23 deterministic checks passed in the local Python environment using only the standard library. Coverage includes orthogonal composition, determinant, invariants, inverse recovery, multiple observer coordinate selections, a constructed projection collision, known-transform matching and rejection of an incompatible point set, scale windows and invalid-input rejection.

## Interpretation boundary

- The matrix API accepts orthogonal transforms; it does not accept arbitrary affine or deforming transformations.
- The implemented observers are coordinate projections that retain three of four coordinates. They are not physical observers or calibrated instruments.
- Collision detection is finite-sample evidence, not a proof about every point of a continuous curve.
- Known-transform matching is tested on full 4D point sets. It does not solve reconstruction from a single 3D projection, which can be non-injective.
- Local/middle/global remain parameter windows, not physical scale transformations.
- Numerical tolerances are finite; the checks are not symbolic proofs.
- The hyperhelix is a mathematical test fixture, not a physical model.

## Decision

The v0.6 gate is passed for the declared finite implementation scope. It establishes that multiple 3D projections can differ while the same 4D point configuration retains its intrinsic Euclidean geometry. It also demonstrates that one observer can lose distinctions recovered by another observer.

## Next gate

Test observer families as a joint map. For a declared finite source set, determine whether the combined observation map is injective, quantify reconstruction stability under noise, and distinguish exact recoverability from merely having fewer projection collisions.
