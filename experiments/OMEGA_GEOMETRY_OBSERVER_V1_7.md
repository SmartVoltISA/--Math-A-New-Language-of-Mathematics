# Ω-GEOMETRY Observer v1.7 — temporal consistency and drift diagnostics

## Status
Implemented and locally executed synthetic numerical prototype. Not validated on physical sensors.

## Model
At each time t, observer i reports y_i(t)=P_i x(t)+ε_i, where P_i is a 3×4 orthonormal projection and ε_i has known positive-definite covariance Σ_i. For every observer and time point, a leave-one-observer-out generalized least-squares estimate is formed from the other observers. The held-out residual is scored with its predictive covariance Σ_i + P_i C_{-i} P_iᵀ.

The temporal classifier distinguishes:
- NO_FAULT_EVIDENCE;
- TRANSIENT_OUTLIER — isolated high residual;
- PERSISTENT_BIAS_OR_FAULT — repeated contradiction;
- PERSISTENT_DRIFT — repeated contradiction with a rising recent residual level;
- INSUFFICIENT_EVIDENCE.

The engine does not automatically exclude observers. It reports candidates for subsequent adjudication.

## State changes versus sensor faults
A simultaneous state change shared consistently by all observers is reconstructed as a new x(t), not a sensor fault. A common-mode sensor bias that exactly reproduces the same observation change is not identifiable from these observations alone. An independent reference, temporal process model, or other external constraint is required.

## Deterministic checks
Local run: 4/4 PASS.
1. Clean sequence remains observation-consistent.
2. A one-time injected outlier is classified as transient.
3. A steadily drifting observer is flagged as persistent drift/fault evidence.
4. A shared state step is detected without flagging an individual observer.

## Seeded synthetic campaign
Seed 20270107; 160 trials; six observers; 24 time points per trial. Covariances and observer normals were randomly generated; state variation and measurement noise were synthetic.

| Metric | Result |
|---|---:|
| Clean sequences falsely flagged as persistent faults | 0/160 (0%) |
| Single transient outlier detected | 159/160 (99.38%) |
| Linear sensor drift detected | 160/160 (100%) |
| Shared state change detected without fault candidates | 157/160 (98.13%) |

These are empirical results for this one synthetic setup, not calibrated real-world rates. The clean false-fault result does not prove a zero false-positive probability. Thresholds are fixed design choices, not calibrated to a target operating rate.

## Limitations and next gates
- Known covariance and independent observer noise are assumed.
- A single time snapshot cannot distinguish common-mode bias from real state change.
- The state-change detector uses a simple adjacent-estimate norm threshold; it is not a physical dynamics model.
- Persistent fault classification is evidence of contradiction, not proof of hardware failure.
- Threshold calibration, confidence intervals, anisotropic fault magnitudes, missing observations, changing geometry and longer drift profiles remain to be tested.
- No physical sensor data or deployment validation is claimed.

Next gate: calibrate thresholds on held-out clean sequences, report confidence intervals and confusion matrices, then test missing channels and multiple simultaneous drifting observers.
