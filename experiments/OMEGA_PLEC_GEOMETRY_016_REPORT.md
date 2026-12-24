# OMEGA-PLEC-GEOMETRY-016 — Shared horizon with four independent flows

## Execution
60 deterministic seeds; 3 arms; 800 steps/run; 180 runs; 576,000 stream-field updates per execution; 900 diagnostic records. Two full executions produced byte-identical CSV. SHA-256: `af5043d2310e5b8b60e23926ac2707bcdce9e93eeb35e6fcd395cd4922e366b8`.

## Question
Can four differently directed, independently cycling flows share one dynamic horizon?

## Model
Each stream has radial flux J_i(r,t)=A_i sin(k_i(r-R0)+phase_i(t)), with distinct amplitudes, radial wave numbers, phases and intrinsic frequencies. The shared horizon is the zero crossing of aggregate flux sum(J_i), selecting the root nearest R0. Controls use four individual roots averaged together, or a static R0. A temporary disturbance changes two stream phases and one stream amplitude.

## Results
| Arm | Phase | Horizon mean | Horizon SD | Root found | Boundary residual |
|---|---|---:|---:|---:|---:|
| Shared aggregate | Baseline | 4.4594 | 1.0978 | 100% | 0.7041 |
| Shared aggregate | Perturbation | 4.7320 | 0.3288 | 100% | 0.5185 |
| Shared aggregate | Recovery | 4.4283 | 0.4529 | 100% | 0.5984 |
| Four individual | Baseline | 4.9250 | 0.3563 | 100% | 0.6638 |
| Four individual | Perturbation | 4.6510 | 0.1716 | 100% | 0.5488 |
| Four individual | Recovery | 4.9203 | 0.3201 | 100% | 0.6831 |
| Static reference | Baseline | 5.0000 | 0.0000 | 100% | 0.6355 |
| Static reference | Perturbation | 5.0000 | 0.0000 | 100% | 0.5693 |
| Static reference | Recovery | 5.0000 | 0.0000 | 100% | 1.1094 |

Phase order: 0.1873 baseline, 0.4044 perturbation, 0.4540 recovery. Collective vector magnitude: 1.4467, 1.3814, 0.9298 respectively.

Paired shared-minus-individual recovery contrasts (120 paired seed/checkpoint records):
- Horizon radius: -0.49196; 95% CI [-0.57643,-0.40748].
- Boundary residual: -0.08475; 95% CI [-0.10828,-0.06122].

## Interpretation
A single aggregate zero-crossing can coexist with four distinct stream phases and intrinsic frequencies in this constructed model. However, the shared horizon is comparatively variable: baseline SD 1.0978 versus 0.3563 for the mean of individual horizons. During recovery its mean returns near baseline, but variability remains.

## Limitations
The radial fluxes are prescribed sinusoids. A zero crossing is partly guaranteed by the oscillatory construction. The model does not derive local conservation, spherical geometry, or a physical/event horizon. The collective vector is a weighted sum, not conserved physical momentum.

## Conclusion
This is a limited compatibility result: independent internal cycles and one aggregate boundary observable can coexist. It does not establish spontaneous formation of a common physical horizon. A stronger test must derive fluxes from local conservation dynamics without prescribing sinusoidal radial fields.