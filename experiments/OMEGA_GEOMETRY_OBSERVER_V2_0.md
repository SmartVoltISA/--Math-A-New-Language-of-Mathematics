# Ω-GEOMETRY Observer v2.0 — active observer design
Date: 2027-01-01

## Purpose
v2.0 adds active selection of the next observer. Instead of accepting an arbitrary next measurement, it scores a candidate pool by the expected improvement in the information matrix under a linear Gaussian observation model.

## Model
Each observer supplies a 3D projection P (3×4) of a latent 4D state and a positive-definite 3×3 noise covariance C. Independent observations contribute Fisher information:
J = Σ Pᵀ C⁻¹ P + εI.
The candidate is scored by one of three objectives:
- logdet: increase in log det(J), equivalent to reducing the volume of the Gaussian uncertainty ellipsoid;
- weakest_direction: increase in the smallest eigenvalue of J, targeting the least-observed direction;
- trace: reduction in trace(J⁻¹), targeting total marginal variance.
A random candidate is the baseline. This is a design criterion under the stated model, not a claim about real sensor systems.

## Reproducible synthetic campaign
- Engine: omega_geometry_observer_v2_0.py
- Runner: omega_geometry_observer_v2_0_campaign.py
- Seed: 20270110
- Trials: 300 paired trials
- Existing observers per trial: 2
- Candidate pool: 60 per trial
- Candidate projection normals: independent standard normal draws in R⁴
- Per-axis noise variances: independent uniform draws on [0.5, 1.5]
- Every policy selects from the same candidate pool within each trial.
- Four deterministic self-tests passed (4/4).

## Results
Mean information gains over 300 trials:

| Policy | Mean logdet gain | Mean weakest-eigenvalue gain | Trials beating random on logdet | Trials beating random on weakest eigenvalue |
|---|---:|---:|---:|---:|
| Random | 1.926440 | 0.604082 | — | — |
| Max logdet | 2.639820 | 1.086881 | 297/300 | 261/300 |
| Max weakest direction | 2.463359 | 1.282035 | 277/300 | 291/300 |
| Min posterior trace | 2.615205 | 1.194684 | 293/300 | 283/300 |

## Interpretation
- Max logdet gave the largest mean logdet gain in this campaign.
- Max weakest direction gave the largest mean gain in the smallest eigenvalue.
- Trace minimization was competitive on both metrics.
- No single policy dominates both objectives. The choice should follow the operational goal: global uncertainty-volume reduction or strengthening the weakest observable direction.

## Limitations
- Synthetic linear projections only; no physical sensor data.
- Gaussian independent noise and known covariance are assumed.
- Candidate pool is finite and generated from the same model family.
- The ridge term ε=10⁻⁹ stabilizes the information matrix; results should be sensitivity-tested against this value.
- The campaign does not yet include observer cost, latency, reliability, correlated noise, nonlinear observation models, or adversarial faults.
- The current objective is expected information gain, not verified improvement in downstream fault isolation.

## Next test
Add cost and reliability constraints, then compare unconstrained selection with cost-aware selection. Separately test whether active selection improves v1.9 fault detection and abstention rates under matched synthetic conditions.
