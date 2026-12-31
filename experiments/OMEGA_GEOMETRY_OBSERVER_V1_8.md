# Ω-GEOMETRY Observer v1.8 — timestamp-aware temporal observer
Date: 2027-01-01

## Status
Implemented as a separate version and executed in the ChatGPT Python environment. Synthetic validation only; no physical sensor validation.

## Design changes
1. Explicit, strictly increasing timestamps. State-change magnitude is measured as ||x(t2)-x(t1)||/(t2-t1), so omitted time points do not compress elapsed time.
2. A channel value may be None. State estimates and leave-one-out residuals use available channels if the remaining projection geometry has rank 4.
3. Per-observer reports include valid residual counts.
4. Invalid timestamps, inconsistent row widths, insufficient state estimates, and rank-deficient fits do not produce a positive fault conclusion.
5. No automatic observer isolation or disabling.

## Deterministic checks
self_tests(): 7/7 PASS. Checks: clean data; transient outlier; persistent drift; shared 4D state transition; one missing channel; sparse timestamps; rejection of non-monotonic timestamps.

## Seeded campaign
Seed 20270108; 160 trials; six observers; 24 time points per trial.

| Measure | Result |
|---|---:|
| Clean sequences falsely flagged as persistent faults | 0/160 |
| Transient outlier detected | 160/160 |
| Linear drift detected | 160/160 |
| Shared 4D state change detected without fault candidates | 158/160 |
| Single missing channel processed with full state sequence retained | 160/160 |
| Sparse timestamp sequence processed | 160/160 |

These counts describe only this seeded synthetic setup. They are not calibrated operating characteristics and do not establish performance on physical sensors.

## Sampling-interval invariance check
A noiseless state trajectory advanced by 0.35 units per time unit was evaluated:
- all 24 samples: maximum estimated rate 0.3500000000000014; state-change flag false;
- every fourth sample, with original timestamps: maximum estimated rate 0.35000000000000053; state-change flag false.

The rate estimate is invariant to this sampling reduction in the tested noiseless case. This addresses the v1.7 index-compression defect.

## Remaining limitations
- Missing channels are supported only while available projection geometry remains full rank.
- State-change threshold is not calibrated against a physical process.
- Known, fixed observer covariance and independent noise are assumed.
- Common-mode ambiguity remains without an independent reference or process constraints.
- The v1.6 maximum-two-fault limitation is not solved by this temporal observer.
- No real sensor data or hardware validation was performed.

## Decision
v1.8 resolves the identified timestamp-compression behavior and supports isolated missing channels when rank permits. It is suitable for further experiments, not yet an authoritative deployment component.
