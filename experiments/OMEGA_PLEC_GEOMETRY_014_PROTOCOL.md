# OMEGA-PLEC-GEOMETRY-014 — Protocol

## Hypothesis
Local exchange between neighboring inner/outer streams can preserve four-stream coherence and directional distinction better than global alignment, while allowing the streams to interact as one corridor.

## Design
- 24 paired deterministic seeds.
- 4 arms; 64 particles/run; 300 steps/run.
- 3 phases: W0 (100 steps), perturbation (100), return (100).
- Periodic 3D cube, side 16.
- Two inner and two outer labeled streams, 16 particles each.
- 96 runs; 1,843,200 particle updates per full execution.

## Dynamics
Within-stream local alignment radius 1.45, coefficient 0.20; short-range repulsion radius 0.32, coefficient 0.025; base noise 0.012; speed 0.20. Local cross-stream exchange coefficient 0.11. Perturbation phase triples noise and adds common +z directional bias 0.055 per update.

## Arms
LOCAL_INTERFACE, NO_CROSS_EXCHANGE, GLOBAL_MEAN_CONTROL, SHUFFLED_INTERFACE.

## Primary diagnostics
Mean/minimum within-stream directional coherence; mean pairwise angular separation of the four stream mean directions; mean dot product for designated neighboring interface pairs.

## Reproducibility
Two full deterministic executions produced identical raw CSV bytes.

## Limitations
Prescribed initial stream identities and directions; abstract particle model; no fluid equations, gravity, spacetime curvature, or emergent horizon equation. The perturbation is intentionally strong.
