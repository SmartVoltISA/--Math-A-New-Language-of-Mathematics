# Ω-026 — Relative Temporal Rate from Two Processes

**Status:** EXECUTED — deterministic synthetic experiment  
**Question:** Can a system infer that another process is changing faster, detect its pause, and detect recovery without being given timestamps?

## Preregistered design

- Two phase processes A and B evolve independently with nominal increments 1.0 and 1.8 per shared observation event.
- Gaussian increment noise: standard deviation 0.08; seed 7.
- B is paused for observer indices 4000–5999; A continues.
- The estimator receives only ordered wrapped phase observations, not timestamps or elapsed-time values.
- The observer compares phase advances in common blocks of 500 observations.
- Baseline relative rate is the median B/A phase-advance ratio over the first eight blocks.
- Pause is flagged when the ratio falls below 30% of baseline.
- Recovery is assessed from blocks after the pause (indices 12 onward).

## Executed results

- Baseline relative rate B/A: **1.797335**
- Pause threshold: **0.539201**
- Detected pause blocks (zero-based): **[8, 9, 10, 11]**
- Pause was injected over observer indices: **4000–5999**
- Median relative rate after recovery: **1.802507**

The measured block ratios were:
`1.791037, 1.787593, 1.787601, 1.796913, 1.815384, 1.799540, 1.797757, 1.807695, 0.028713, 0.035945, 0.033562, 0.030832, 1.790475, 1.803912, 1.804694, 1.801218, 1.802396, 1.814129, 1.802634, 1.807787, 1.790410, 1.802619, 1.799657, 1.787976`.

## Result

**SUPPORTED in this synthetic setup:** Using a shared observation sequence as a relational reference, the estimator recovered B's relative phase rate (about 1.8 times A), detected all four blocks overlapping the pause, and observed return to baseline after recovery.

**NOT ESTABLISHED:** This does not derive absolute time, absolute speed, or physical time. The common observer's block boundaries provide a shared comparison frame. The system infers a relative rate, not a duration in seconds.

## Interpretation for Ω

This is evidence for a narrower proposition: temporal rate can be represented relationally as the ratio of change in one process to change in another. A pause is detectable as a collapse of one process's change relative to the continuing reference process.

Candidate relational measure:
[
v_{B/A} = \frac{\Delta \phi_B}{\Delta \phi_A}
]
This is a ratio of process changes, not a universal time equation.

## Limitations and next test

- Synthetic phase oscillators, not physical measurements.
- A and B are observed in common blocks; this is an implicit shared observation reference.
- The pause is exact in the generator; no noisy/ambiguous pause boundary was tested.
- No memory module or adaptive relation learning was included yet.
- Absolute time remains unidentifiable if no independent reference process or physical clock is available.

Next: remove the fixed common block schedule and test event-driven/asynchronous observation, memory-based alignment, and robustness to missing observations.
## Reproduction

```bash
python experiments/omega_relative_temporal_rate_two_processes_026.py
```
