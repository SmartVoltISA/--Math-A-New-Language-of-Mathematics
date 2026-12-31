# Ω-ZERO Engine v1.1 — Automatic Detection and Multi-Observer Qualification

**Status:** working prototype; 19 deterministic self-tests passed locally.

## Purpose
v1.0 required the caller to provide a zero-mechanism type. v1.1 adds automatic detection over a finite, explicit input grammar and compares observer-labelled observations. It preserves multiple candidates rather than forcing one interpretation.

## Implemented input grammar
- `value`: scalar zero test.
- `vector`: componentwise zero-vector test.
- `matrix`: zero-matrix test and square-matrix determinant test.
- `terms`: aggregate cancellation versus all-terms-zero distinction.
- `distance`, `distinct_points`, `metric_kind`: metric contradiction, pseudometric zero, or unresolved metric/pseudometric ambiguity.
- `states` and `outputs`: collisions where distinct supplied states have equal supplied outputs.
- `start` and `end`: equality-based cycle-closure signal.
- `residual` and `tolerance`: exact or tolerance-based residual zero.

## Multi-observer comparison
`compare_observers` compares outputs from multiple named observers for the same supplied state. It reports agreements, disagreements, and states observed by only one channel. Agreement is limited to supplied observations; it does not establish global equivalence or complete reconstruction.

## Qualification
Candidates carry categorical evidence statuses. No arbitrary confidence percentage is generated. Multiple candidates remain visible. A zero matrix can also have zero determinant; the determinant candidate is marked as implied by the zero-matrix result.

## Dimension and scale
The engine retains `dimension`, `scale`, `observer`, and `scope` metadata. It does **not** infer dimension, discover scale transformations, or claim that 2D/3D/4D labels establish a physical structure. These are explicit next-stage capabilities, requiring represented transformations and cross-scale data.

## Test result
19/19 deterministic tests passed:
scalar zero/nonzero; zero/nonzero vector; zero matrix; singular nonzero matrix; cancellation; all-zero terms; metric contradiction; pseudometric; unknown metric ambiguity; observer collision; cycle closure; residual tolerance; metadata retention; observer disagreement/agreement; no unsupported inference from metadata alone; multiple candidate preservation.

## Known limitations
- Finite grammar only; arbitrary untyped expressions cannot be inferred reliably.
- Determinant uses floating-point elimination, not exact symbolic arithmetic.
- No general symbolic root solving, arbitrary operator-kernel calculation, topology/measure certificates, geometric dimension inference, scale-map estimation, or physical-law discovery.
- The engine detects properties in supplied data; it does not prove that supplied data faithfully models a physical system.

## Next gate
Add explicit typed transformation records between dimensions and scales; test invariant preservation, information loss, observer complementarity, and local-to-global/global-to-local consistency. Keep mathematical proof obligations separate from empirical physical validation.
