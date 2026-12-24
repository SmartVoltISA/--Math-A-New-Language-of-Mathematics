# OMEGA-PLEC-TIME-011 — Four-stream nested-cycle and emergent-boundary test

## Status
Executed twice with byte-identical raw CSV. 60 paired seeds × 4 arms = 240 runs; 64 phase oscillators/run; 1,200 Euler steps/run; 18,432,000 oscillator-step updates. Raw CSV SHA-256: fe2fd79c4bd4ff81d6e7d35943628e8ac00fd0a9d5bbfc962ada89bd92180fde.

## Question
Can a boundary-like feature emerge from four nested cyclic streams without imposing a central restoring force or a fixed horizon radius?

## Model
Synthetic Kuramoto-style phase network: four groups of 16 oscillators, interpreted as two inner and two outer streams. Radial group coordinates [0.25, 0.40, 0.70, 0.85]. Natural frequencies [0.82, 0.61, 0.43, 0.27] plus seeded Gaussian heterogeneity (SD 0.055). dt=0.02; 1,200 steps. During steps 300–749, outer groups receive +0.30 frequency shift; then W0 conditions return.

The boundary is not assigned a radius. At each measurement, calculate group phase coherence R_g and choose the midpoint between adjacent groups with the largest absolute radial gradient |ΔR/Δr|. This is a coarse coherence-interface proxy, not a physical horizon.

## Arms
- NO_CROSS: within-pair coupling only.
- TWO_STREAM: reduced two-channel cross-coupling control.
- FULL_CROSS: four-stream cross-coupling.
- SHUFFLED_CROSS: same cross-coupling strengths with pairing permuted.

## Mean results (60 seeds)
| Arm | Coherence W0 | Coherence W1 | Return | Boundary W0 | Boundary W1 | Boundary return |
|---|---:|---:|---:|---:|---:|---:|
| NO_CROSS | 0.4562 | 0.7516 | 0.9456 | 0.5358 | 0.5188 | 0.5150 |
| TWO_STREAM | 0.4587 | 0.7515 | 0.9431 | 0.5301 | 0.5114 | 0.5004 |
| FULL_CROSS | 0.4630 | 0.7574 | 0.9428 | 0.5406 | 0.5170 | 0.4956 |
| SHUFFLED_CROSS | 0.4639 | 0.7588 | 0.9481 | 0.5376 | 0.5180 | 0.5043 |

## Paired contrasts
FULL_CROSS − NO_CROSS:
- Coherence W0: +0.00682; 95% CI [+0.00143,+0.01221], p=0.0141.
- Coherence W1: +0.00581; 95% CI [−0.00344,+0.01507], p=0.2137.
- Coherence return: −0.00280; 95% CI [−0.01306,+0.00746], p=0.5873.
- Boundary W0: +0.00488; 95% CI [−0.02056,+0.03031], p=0.7028.
- Boundary W1: −0.00178; 95% CI [−0.04143,+0.03787], p=0.9287.
- Boundary return: −0.01941; 95% CI [−0.06708,+0.02827], p=0.4186.

FULL_CROSS − SHUFFLED_CROSS:
- Coherence W0: −0.00086; 95% CI [−0.00294,+0.00122], p=0.4124.
- Coherence W1: −0.00143; 95% CI [−0.00635,+0.00348], p=0.5620.
- Coherence return: −0.00530; 95% CI [−0.01239,+0.00179], p=0.1398.
- Boundary W0: +0.00300; 95% CI [−0.01675,+0.02275], p=0.7622.
- Boundary W1: −0.00103; 95% CI [−0.02282,+0.02075], p=0.9249.
- Boundary return: −0.00872; 95% CI [−0.04231,+0.02487], p=0.6055.

## Interpretation
1. Cross-coupling does not produce a robust increase in global phase coherence over controls during W1 or return.
2. The inferred boundary location is not significantly different between FULL_CROSS, NO_CROSS, and SHUFFLED_CROSS in any phase.
3. The boundary diagnostic has only three possible positions because there are four radial groups; this is a coarse measurement.
4. This model contains no spatial particle transport, pressure, gravity, curvature, or field equations. It cannot establish a physical event horizon, toroidal universe, or new law of time.
5. The central claim — that the specific four-stream interaction creates a unique emergent boundary — is NOT SUPPORTED by TIME-011.

## What this establishes
A reproducible baseline for nested phase cycles, changing conditions, and a data-derived coherence interface. A phase-coherence gradient alone is insufficient evidence for an emergent geometric horizon.

## Next decisive test
Build a spatial transport model with four counter-directed streams, local mass/flux conservation, and no imposed central potential. Infer boundaries from flux reversal and density/curvature diagnostics; compare two-stream, isotropic, and randomized controls.

## Reproducibility
Seeds 2000–2059; 240 runs; raw CSV SHA-256: fe2fd79c4bd4ff81d6e7d35943628e8ac00fd0a9d5bbfc962ada89bd92180fde.