# OMEGA-PLEC-TIME-011 — Protocol

## Preregistered question
Does four-stream cross-coupling produce a stable, data-derived radial coherence boundary absent or weaker in controls?

## Primary endpoints
Per-run mean inferred boundary during W1 and return W0. Boundary = midpoint between adjacent radial groups where the absolute radial gradient of group phase coherence is maximal.

## Secondary endpoints
Global phase coherence by phase; boundary switch rate; paired contrasts FULL_CROSS vs NO_CROSS and FULL_CROSS vs SHUFFLED_CROSS.

## Design
60 seeds (2000–2059), 4 arms, 64 oscillators/run, 1,200 Euler steps, dt=0.02. Identical initial conditions across arms per seed. W0 steps 0–299; W1 steps 300–749; W0 return steps 750–1199. Outer groups receive +0.30 intrinsic-frequency shift during W1.

## Controls
NO_CROSS; TWO_STREAM; SHUFFLED_CROSS. No central restoring force, fixed horizon radius, or imposed toroidal geometry.

## Analysis
Paired t intervals/tests across seeds; descriptive arm means. Exploratory, no familywise correction. Deterministic repeat required to match raw CSV byte-for-byte.

## Limitations
Four predefined radial groups in a phase-network model, not a spatial fluid model. The inferred boundary is a coarse coherence-gradient proxy, not a physical horizon.