# Ω-GEOMETRY Observer — stress experiments
Date: 2027-01-01
Status: exploratory synthetic stress tests; not physical validation.

## Scope and execution note

This campaign probes the committed v1.6 detector and v1.7 temporal classifier beyond their original seeded reports. The mathematical routines used in the stress harness were transcribed from the fetched committed source implementations; the harness is a separate experiment and is not a byte-for-byte execution of each file's `__main__` entry point. Results below are deterministic for the stated seeds and setup.

Random generators use NumPy `default_rng`. Six observers were generated from Gaussian 4D normals; each observer covariance was positive definite and generated from a random matrix construction. Trials with geometries not retaining rank 4 after any two-observer removal were excluded. The main fault campaign used 200 trials per condition, measurement noise covariance scale 0.08, and independent additive fault vectors.

## Experiment A — v1.6 fault count and isolation

For each trial, a random 4D state was observed by six 3D projection observers. Faulted observers received independent Gaussian additive perturbations with amplitude scale 2.5. The detector's configured hypothesis family permits at most two excluded observers.

| Injected faulty observers | Exact correct isolation | Wrong isolation | Healthy result | Abstention |
|---:|---:|---:|---:|---:|
| 1 | 155/200 (77.5%) | 0 | 9 | 36 |
| 2 | 179/200 (89.5%) | 7 | 0 | 14 |
| 3 | 0/200 | 192 | 0 | 8 |

Interpretation:
- One- and two-fault detection is effective in this synthetic setting, but not perfect.
- Three simultaneous faults are outside the model family. In 192/200 cases the detector isolated an incorrect subset of at most two observers rather than abstaining. This is a significant known model-boundary failure.
- The detector must not be used as an unrestricted fault-count estimator. A model-adequacy gate or explicit "fault count may exceed supported maximum" warning is needed.

## Experiment B — v1.6 sensitivity to fault magnitude

One faulty observer among six, 200 trials per amplitude, same synthetic geometry/noise construction.

| Fault amplitude scale | Exact isolation | Wrong isolation | Healthy result | Abstention |
|---:|---:|---:|---:|---:|
| 0.5 | 23/200 (11.5%) | 1 | 143 | 33 |
| 1.0 | 93/200 (46.5%) | 0 | 66 | 41 |
| 1.5 | 136/200 (68.0%) | 0 | 24 | 40 |
| 2.5 | 155/200 (77.5%) | 0 | 9 | 36 |
| 4.0 | 160/200 (80.0%) | 0 | 5 | 35 |

Interpretation: small faults are frequently treated as healthy or inconclusive. This is expected under fixed thresholds and a penalty, but the operating curve must be characterized before deployment.

## Experiment C — v1.6 clean-data noise sweep

150 clean trials per covariance scale; six observers, no injected faults.

| Covariance scale | False isolation | Abstention | Healthy |
|---:|---:|---:|---:|
| 0.02 | 2/150 | 5/150 | 143/150 |
| 0.08 | 1/150 | 6/150 | 143/150 |
| 0.20 | 1/150 | 4/150 | 145/150 |
| 0.50 | 2/150 | 6/150 | 142/150 |

Interpretation: this small sweep does not show a strong monotonic relationship between the scale parameter and false isolation. It is not a calibrated false-positive study; larger stratified campaigns and confidence intervals are required.

## Experiment D — v1.7 missing data behavior

- Removing one observer measurement from a single timestamp makes the row length inconsistent. The current implementation returns `INSUFFICIENT_EVIDENCE` for the entire sequence rather than processing available channels.
- Removing entire timestamps is not represented explicitly: the function accepts the shortened sequence but has no timestamp input and compresses the time axis.

A targeted gradual-state test used a true per-sample state increment of 0.35 in one coordinate:
- all 24 samples present: `state_change_detected = false`;
- only every fourth sample retained (6 samples): `state_change_detected = true`.

This demonstrates a sampling-interval dependency: the same underlying gradual trajectory can cross the fixed adjacent-estimate norm threshold when intermediate samples are omitted. The algorithm needs explicit timestamps or a time-normalized transition model.

## Experiment E — common-mode measurement offset

A constant 3D offset vector was added to every observer from the midpoint onward. The temporal classifier returned five fault candidates out of six and also reported a state change. This is not a clean common-state transition: a common additive vector in each observer's local 3D coordinates is generally not equal to a single shared 4D state displacement projected through each observer's P matrix.

The result shows the classifier can report widespread contradictions under a shared measurement disturbance. It does not resolve common-mode ambiguity. A physically meaningful common-mode test must inject a shared 4D state displacement `P_i dx` into each observer; the original v1.7 deterministic test already checks that special case.

## Findings and engineering decisions

1. **v1.6 must disclose its supported fault-count limit.** With three faults it can confidently isolate the wrong pair. Add a model-adequacy/unsupported-fault-count safeguard or require external redundancy.
2. **v1.6 needs calibrated detection curves.** Weak faults are often missed or produce abstention; thresholds and penalty should be tuned on held-out clean/fault datasets.
3. **v1.7 needs explicit missing-data semantics.** Missing one channel currently invalidates the full sequence.
4. **v1.7 needs timestamps.** Without them, omitted samples distort the apparent rate/magnitude of state change.
5. **Common-mode ambiguity remains.** Distinguishing sensor common-mode disturbance from real state change requires independent reference information, a process model, or additional physical constraints.

## Validation status

- Exploratory synthetic stress tests: **COMPLETED**.
- Known limitations reproduced: **YES**.
- Physical sensor validation: **NOT PERFORMED**.
- Statistical calibration / confidence intervals: **NOT PERFORMED**.
- Recommendation: implement the v1.6 fault-count adequacy gate and v1.7 timestamp/missing-data support before integrating these engines as authoritative Ω-CORE components.
