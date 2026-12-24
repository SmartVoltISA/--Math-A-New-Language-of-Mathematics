# OMEGA-PLEC-GEOMETRY-016 — Protocol

- Hypothesis: four differently directed, independently cycling flows can share a dynamic horizon defined by the zero crossing of aggregate radial flux.
- Design: 60 deterministic seeds; 3 arms; 800 steps/run; 180 runs; 576,000 stream-field updates per execution; two byte-identical executions.
- Flux: J_i(r,t)=A_i sin(k_i(r-R0)+phase_i(t)); each stream has its own amplitude, radial wave number, phase and intrinsic frequency.
- Disturbance: two phases and one amplitude are temporarily changed.
- Arms: shared aggregate zero; mean of four individual zeros; static reference R0.
- Metrics: horizon radius, root existence, boundary residual, collective-vector magnitude, phase order, frequency spread.
- Limitations: prescribed sinusoidal fields; no local conservation law, no emergent spherical geometry, and no physical event-horizon equation. Root existence is partly guaranteed by oscillatory construction.