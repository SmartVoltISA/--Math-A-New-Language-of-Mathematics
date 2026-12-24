# OMEGA-PLEC-GEOMETRY-012 — Protocol

## Preregistered question
Does a four-stream initial organization generate a reproducible toroidal concentration or circulation signature without a central potential, fixed torus, or fixed horizon?

## Design
- 3D periodic cube, side 10.
- 72 particles per run; 360 integration steps; dt=0.025.
- 40 paired seeds (5000–5039).
- Four arms: FOUR_STREAM, TWO_STREAM, ISOTROPIC, RANDOM_BALANCED.
- Local alignment radius 1.25; repulsion radius 0.42.
- Alignment coefficient 0.22; repulsion coefficient 0.10; noise 0.035.
- Constant particle speed 0.18.
- Two complete executions required to match the corrected CSV byte-for-byte.

## Primary diagnostics
Fixed-width toroidal occupancy (tube radius 0.80) around an axis inferred from angular momentum; fixed-width spherical-shell occupancy (radial tolerance 0.80); circulation around inferred axis.

## Secondary diagnostics
Inferred major radius and covariance shape anisotropy.

## Controls
Two-stream, isotropic, and balanced random directions. Same seed and particle count across arms.

## Exclusions
No central restoring force, imposed torus, prescribed horizon radius, or gravitational potential.

## Statistical analysis
Paired t intervals/tests across 40 seeds. Exploratory comparisons; no familywise multiplicity correction.

## Diagnostic correction
Quantile-normalized tube occupancy was discarded because it fixed occupancy near 70% by construction. Only fixed-width occupancy is reported.

## Limitations
Synthetic active-particle model; not a fluid, plasma, cosmological, or relativistic simulation. Initial stream directions are prescribed, so spontaneous generation of four streams is not tested.