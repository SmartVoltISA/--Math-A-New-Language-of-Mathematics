# Ω-018 — Blind Online Detection of Structural Change

**Status:** executed locally; synthetic benchmark; limited positive result.

## Question

Can a system receive a continuous stream without being told the transition time, learn an initial visible mechanism, and detect whether a later change is in hidden-state dynamics, a hidden influence link, or a visible rule?

## Design

- Four observed binary input/output channels and one hidden binary state.
- Visible input-parent pairs are fixed by the benchmark; their Boolean truth tables are not supplied to the learner.
- The learner estimates the visible truth tables from the first 600 observations.
- A hidden one-bit Markov state initially influences output channel 0.
- Exactly one of four cases occurs per stream:
  - stable: no change;
  - state: hidden-state flip probability changes from 0.03 to 0.40;
  - link: hidden influence moves from output 0 to output 2;
  - rule: the visible Boolean rule for output 2 changes.
- Transition time is randomized between steps 1100 and 1500. The detector is not given the transition time.
- Measurement noise: 1%.
- Baseline: first 600 steps. Rolling window: 400 steps. Scan stride: 20 steps.
- Calibration: 200 independent stable streams (seeds 1000–1199).
- Test: 200 independent streams per class (seeds 3000–3199).
- Channel-specific thresholds are the 99th percentile of maximum absolute feature deviations in the independent stable calibration streams.
- The online detector uses residual autocorrelation and residual-mean changes. It emits state/link/rule or no detection.

## Results

| Stream class | Correct detection after transition | Wrong type | Missed | Mean detection delay |
|---|---:|---:|---:|---:|
| Hidden-state dynamics change | 155/200 (77.5%) | 2 | 43 | 188.4 steps |
| Hidden influence link moves | 160/200 (80.0%) | 8 | 32 | 387.7 steps |
| Visible rule changes | 200/200 (100%) | 0 | 0 | 101.4 steps |
| Stable | 5/200 false alarms (2.5%) | — | — | — |

Stable-stream test produced 5 false alarms in 200 streams (2.5%). The table's first row for stable is therefore **5/200 false alarms**, not zero.

No detections were recorded before the actual randomized transition in the three changing classes.

## Interpretation

1. The detector can discover changes online without receiving the change time, in this restricted synthetic setting.
2. Visible-rule changes were easiest to identify because they produced a clear persistent residual-mean shift.
3. Hidden-state and hidden-link changes were harder. The link relocation had a longer mean detection delay because the detector waits for evidence in rolling windows.
4. Stable-stream false-alarm rate was 2.5% on 200 independent test streams. Calibration is finite and does not guarantee a future rate.
5. This is not general mechanism discovery: visible parent pairs are fixed by the benchmark, only one hidden bit is used, and exactly one change type occurs per stream.
6. The detector does not reconstruct the hidden state trajectory or an arbitrary hidden graph.

## Decision

**Ω-018: PARTIAL SUPPORT.** Blind online change detection is feasible for these three specified change types, but performance is uneven. The next experiment should test mixed simultaneous changes, unknown visible parent sets, multiple hidden states, and longer false-alarm horizons.

## Reproduction

Run:

    python omega_blind_online_structural_change_018.py

The script writes OMEGA_018_RESULTS.json with calibrated thresholds and test metrics.
