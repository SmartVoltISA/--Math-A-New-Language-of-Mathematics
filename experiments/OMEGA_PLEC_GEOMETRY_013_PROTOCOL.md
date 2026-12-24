# OMEGA-PLEC-GEOMETRY-013 — Protocol

## Question
When the four streams themselves define the corridor, do they remain active, distinct, and mutually organized under local interactions and cross-stream coupling?

## Design
- 3D periodic cube, side 12.
- 4 streams × 24 particles = 96 particles/run.
- 40 paired seeds (7000–7039).
- 4 arms, 500 steps/run, dt=0.02.
- 160 runs; 7,680,000 particle updates per execution.
- Identical seeded initial positions across arms.

## Dynamics
Constant particle speed 0.16. Local same-stream alignment radius 1.55; short-range repulsion radius 0.38; alignment coefficient 0.28; repulsion coefficient 0.035; noise 0.025. Full cross-stream coupling coefficient 0.045 toward global mean velocity; weak control uses one-quarter of that coefficient.

## Arms
FOUR_STREAM_COHERENT, FOUR_STREAM_WEAK_CROSS, TWO_STREAM_CONTROL, RANDOM_LABEL_CONTROL.

## Primary diagnostics
Mean and minimum within-stream directional coherence; mean pairwise angular separation of stream mean directions; opposition score for designated opposing pairs; stream centroid separation.

## Reproducibility
Two complete deterministic executions; raw CSV SHA-256 must match.

## Limitations
Initial streams and directions are prescribed. Cross-stream global-mean coupling is an explicit alignment force and may merge directions. This is not a physical fluid, plasma, or cosmological model. No gravitational or relativistic equations are included.