# Ω-Transfer v1 — transfer, parameter change and drift
**Date:** 2027-01-01  
**Classification:** synthetic transfer benchmark; not physical validation

## Question
Can remembered structure transfer to a wider input range, survive parameter changes, and detect when the underlying law family changes?

## Systems
- A: independently selects a candidate family from each episode's fitting data.
- B: freezes a remembered family and refits only its coefficients.
- C: treats the stored family as a provisional hypothesis, challenges it with a current independent candidate, and may revise it after held-out validation.

## Protocol
- Seeds: 20270131, 20270201, 20270202, 20270203, 20270204; streams/seed: 4; episodes/stream: 50; total episodes: 1000.
- Each episode: 12 fitting points and 6 held-out validation points.
- Four streams begin with different stable families; parameter values vary.
- Episodes 0–19: training range; 20–39: wider transfer range; 40–49: drift phase.
- In one stream the underlying family changes to an unseen cubic law; another stream changes coefficients while preserving its family.
- Noise sigma: 0.04.

## Results
| System | Mean RMSE | Median RMSE | P90 RMSE | Change vs A |
|---|---:|---:|---:|---:|
| A_episode_induction | 0.07696 | 0.04785 | 0.12892 | +0.00% |
| B_frozen_memory | 0.06940 | 0.04773 | 0.13196 | -9.83% |
| C_revisable_memory | 0.06641 | 0.04600 | 0.11458 | -13.71% |

## Diagnostics
- C_correct_known_family: 633 / 950 known-family episodes
- C_abstain_unknown: 17 / 50 unknown-family episodes
- C_wrong_unknown_accept: 33 / 50 unknown-family episodes
- C_detected_drift: 10
- C_preserved_parameter_change: 91
- transfer_trials: 400
- unknown_trials: 50
- known_trials: 950

## Per-seed
### 20270131
- A_episode_induction: 0.06889
- B_frozen_memory: 0.07263
- C_revisable_memory: 0.06683
### 20270201
- A_episode_induction: 0.08027
- B_frozen_memory: 0.07398
- C_revisable_memory: 0.07001
### 20270202
- A_episode_induction: 0.06341
- B_frozen_memory: 0.06301
- C_revisable_memory: 0.06131
### 20270203
- A_episode_induction: 0.10184
- B_frozen_memory: 0.06603
- C_revisable_memory: 0.06480
### 20270204
- A_episode_induction: 0.07040
- B_frozen_memory: 0.07134
- C_revisable_memory: 0.06911

## Limitations
- The benchmark uses a small predeclared family set.
- Unknown cubic family appears only in one stream's final drift phase.
- Memory logic is a deliberately simple baseline, not a mature learning algorithm.
- Validation uses six points and may be noisy.
- Synthetic results do not establish real-world or physical-law transfer.

## Interpretation
Memory is useful only if its structural prior transfers better than fresh induction and remains revisable under drift. The revisable-memory baseline has lower aggregate RMSE here, but it still accepts the unknown family in 33 of 50 cases. This is not a robust unknown-law detector. Results must not be interpreted as evidence that Ω has discovered physical laws.
