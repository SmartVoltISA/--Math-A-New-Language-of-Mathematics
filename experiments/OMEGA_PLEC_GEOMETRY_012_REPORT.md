# OMEGA-PLEC-GEOMETRY-012 — Spatial Emergence Test

## Status
Executed twice with byte-identical corrected raw CSV. 40 paired seeds × 4 arms = 160 runs; 72 particles/run; 360 steps/run; 4,147,200 particle updates per complete execution.
Corrected raw CSV SHA-256: 12c8d5e57fc8cc5e255295e67bb218fa5328f5ac2c8f4e4898f85af5c8467431

## Question
Can four interacting streams produce a toroidal corridor or a distinct geometric boundary without an imposed central potential, fixed torus, or fixed horizon?

## Model
3D periodic cube, side length 10. Each run contains 72 constant-speed active particles. Local alignment, short-range repulsion, and isotropic noise update velocities. Particle number is conserved; periodic boundaries prevent escape. There is no central restoring potential, no imposed toroidal geometry, and no fixed horizon.

Four-stream initialization assigns equal populations to four orthogonal directions (+x, −x, +y, −y). Controls are two-stream (+x/−x), isotropic random directions, and balanced random directions. Identical seed values are used across arms for paired comparison.

The inferred axis is calculated from total angular momentum, not prescribed. Toroidal occupancy is measured as the fraction of particles inside a tube of fixed radius 0.80 around a ring whose major radius is estimated from the median cylindrical radius. Spherical-shell occupancy uses a fixed radial tolerance of 0.80. Circulation is measured around the inferred angular-momentum axis. Shape anisotropy is derived from the eigenvalues of the particle-position covariance matrix.

## Important diagnostic correction
An initial diagnostic used a 70th-percentile tube width, which mechanically fixed occupancy near 70%. That metric was invalid and discarded. All reported results use fixed-width geometry diagnostics.

## Results at final checkpoint (means, 40 seeds)
| Arm | Toroidal occupancy | Spherical-shell occupancy | Circulation | Inferred major radius | Shape anisotropy |
|---|---:|---:|---:|---:|---:|
| FOUR_STREAM | 0.05556 | 0.43646 | 0.13520 | 3.76654 | 0.13966 |
| TWO_STREAM | 0.04514 | 0.44201 | 0.13277 | 3.72621 | 0.13332 |
| ISOTROPIC | 0.05382 | 0.43438 | 0.12674 | 3.70689 | 0.14334 |
| RANDOM_BALANCED | 0.05625 | 0.43750 | 0.12678 | 3.78886 | 0.13915 |

## Paired contrasts: FOUR_STREAM minus control
| Metric | Control | Difference | 95% CI | p |
|---|---|---:|---:|---:|
| Toroidal occupancy | TWO_STREAM | +0.01042 | −0.00017…+0.02100 | 0.0536 |
| Toroidal occupancy | ISOTROPIC | +0.00174 | −0.00901…+0.01248 | 0.7456 |
| Toroidal occupancy | RANDOM_BALANCED | −0.00069 | −0.01666…+0.01527 | 0.9304 |
| Circulation | TWO_STREAM | +0.00243 | −0.01782…+0.02268 | 0.8094 |
| Circulation | ISOTROPIC | +0.00846 | −0.02667…+0.04359 | 0.6290 |
| Circulation | RANDOM_BALANCED | +0.00842 | −0.02516…+0.04200 | 0.6148 |

No paired contrast establishes a reliable four-stream advantage. The borderline toroidal-occupancy contrast against TWO_STREAM (p=0.0536) does not meet a conventional 0.05 threshold and is not replicated against the other controls.

## Conclusion
The four-stream initialization did not produce a robust toroidal concentration, distinctive circulation, or unique geometric signature. In this model, the proposed toroidal corridor did not emerge.

This is a negative result for this particular active-particle model, not a disproof of the broader Ω hypothesis or of toroidal structures in physical systems.

## Limitations
- Initial velocity directions encode four streams; they are not generated spontaneously.
- A periodic cube is not a model of cosmological spacetime.
- The inferred angular-momentum axis and toroidal diagnostic are descriptive measurements, not physical horizon detection.
- No gravity, general relativity, fluid pressure, electromagnetic field equations, or relativistic causal structure are included.
- The model is a synthetic active-matter toy model, not a physical experiment.

## Next decisive step
A stronger test requires deriving the four streams from local conservation laws and interaction rules rather than assigning stream labels at initialization. Then compare with controls under matched energy, density, and update budgets. Only after that should a dynamic boundary be inferred from flux reversal or density gradients.