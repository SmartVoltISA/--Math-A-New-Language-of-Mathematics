# Ω-016 — Blind Mechanism Learning and Hidden-Link Transition Detection

**Status:** executed locally; synthetic proof-of-concept; limited support.

## Question

Can a learner infer visible input-output mechanisms without being given their rules, detect a hidden influence-link relocation without knowing its time, and infer the post-transition mechanism?

## Design

- Six observed binary input channels and one hidden binary state.
- Inputs are independently randomized at each step.
- The hidden state is generated as XOR of observed inputs 0 and 1. The learner is not told this rule.
- Each output has an unknown two-input XOR rule selected from observed channels other than 0 and 1.
- Before transition, the hidden state also influences output 0. After transition, that influence is removed from output 0 and added to output 3.
- Transition time is randomized in [300, 400); the learner is not given it.
- Measurement noise: 0%, 1%, and 3%.
- Candidate visible parent sets contain 0–4 inputs. The learner exhaustively searches subsets and fits a Boolean truth table by observed frequencies.
- Baseline models are fitted on the first 160 observations.
- A rolling 80-step window is evaluated every 10 steps against the frozen baseline models. The score is the largest prediction error across output channels.
- Calibration uses 200 independent stable systems. Threshold = 99th percentile of each calibration run's maximum scan score.
- Test uses 100 independent transition systems and 100 independent stable systems per noise level. Test seeds are disjoint from calibration seeds.
- After a transition, models are refitted on a later 160-step segment to evaluate whether the new parent sets can be recovered. This retrospective refit is for evaluation, not for transition triggering.

## Results

| Noise | Threshold | Transition detected after change | Early detections | Missed | Stable false alarms | Mean delay |
|---:|---:|---:|---:|---:|---:|---:|
| 0% | 0.000 | 100/100 | 0 | 0 | 0/100 | 6.87 steps |
| 1% | 0.075 | 99/100 | 1 | 0 | 2/100 | 16.32 steps |
| 3% | 0.138 | 100/100 | 0 | 0 | 1/100 | 22.67 steps |

Parent-set recovery, among detected transition runs:

| Noise | All 6 pre-transition parent sets exact | All 6 post-transition parent sets exact |
|---:|---:|---:|
| 0% | 100% | 100% |
| 1% | 100% | 100% |
| 3% | 98% | 99% |

The learned post-transition structure identifies the hidden influence inputs 0 and 1 as part of output 3's observed truth table, and no longer as part of output 0's truth table. The learner does not label them as a hidden state; it discovers their predictive role in the observed mapping.

## Interpretation

1. **Supported in this testbed:** the learner can infer the pre-transition Boolean input-output mappings from data without being told the rules.
2. **Supported in this testbed:** a frozen pre-transition model produces a detectable prediction-error shift when the hidden influence link moves.
3. **Supported in this testbed:** refitting after the transition recovers the changed observed parent sets at high rates.
4. **Not proven:** this is not unrestricted mechanism discovery. The candidate family is binary Boolean truth tables with at most four observed parents; the true hidden state is itself a known-to-the-generator function of observed inputs.
5. **Not proven:** the learner does not reconstruct an independent latent node or distinguish all causally different models that make identical predictions.
6. **Operational limitation:** at 1% noise, one transition run crossed the threshold before the true change and two stable runs generated false alarms. The finite calibration/test sizes do not guarantee future error rates.
7. **Observability limitation:** a hidden structural change that leaves the observed input-output distribution unchanged cannot be detected by this method.

## Reproduction

Run:

    python omega_blind_mechanism_learning_016.py

The script writes OMEGA_016_RESULTS.json with the thresholds and per-noise results.

## Decision

**Ω-016: LIMITED SUPPORT.** This is a stronger result than residual-only detection: the learner is not given the visible Boolean rules or transition time, and it recovers the observed mappings before and after the link relocation. The result remains bounded by the candidate family and synthetic data. The next test should remove the assumption that the hidden state is a deterministic function of observed inputs, and test partial observability, stochastic hidden dynamics, and simultaneous rule changes.
