# OMEGA-PLEC-GEOMETRY-015 — Protocol

## Hypothesis
A collective resultant vector can remain organized while four constituent streams preserve distinct cyclic phases and intrinsic rates.

## Design
30 paired deterministic seeds; 4 coupling levels (0, 0.08, 0.25, 0.60); 3 arms; 500 steps/run; 360 runs total.

## Conditions
- VECTOR_PLUS_CYCLES: coupling aligns common axes; phases evolve at distinct intrinsic rates.
- PHASE_LOCKED_CONTROL: same axis coupling plus direct phase attraction to the circular mean.
- INDEPENDENT_CONTROL: no common-axis coupling.

## Dynamics
Four phases initialized near quadrature, with distinct intrinsic angular frequencies. Each stream vector is the normalized sum of its common axis and a transverse cyclic component. A temporary increased-noise interval is applied during steps 151–300.

## Metrics
Collective resultant-vector magnitude, collective axis z component, and phase order parameter.

## Reproducibility
Two complete runs produced byte-identical CSV.

## Scope
This is an abstract phase/vector model. Common axis and cyclic components are explicit assumptions; it does not demonstrate spontaneous emergence or physical reality.
