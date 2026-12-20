# Ω-015 — Detecting a Hidden Mechanism-Link Transition

**Status:** executed locally; synthetic proof-of-concept; not a general theory of causal discovery.

## Question

Can an observer detect that a hidden variable has changed which observed subsystem it influences, estimate when the change occurred, and avoid confusing ordinary fluctuations with structural change?

## Preregistered test design

- Six observed binary input/output channels and one hidden binary state.
- The visible baseline mechanism is fixed and known to the experimenter: each output has a specified XOR relation to two observed inputs.
- The hidden bit is independently randomized at each step and is never exposed to the learner.
- Before the transition, the hidden bit influences output channel 0. After the transition, it influences output channel 3. This is a change in the hidden influence link, not merely a change in the hidden bit's value.
- Transition time is randomized between steps 250 and 349.
- Three measurement-noise levels: 0%, 1%, 3%.
- A baseline of 100 steps is used. A rolling 60-step window is evaluated every 10 steps.
- Score: maximum across output channels of the absolute difference between the rolling residual mean and the baseline residual mean.
- Calibration: 200 independent no-transition seeds (1000–1199). Threshold is the 99th percentile of each calibration run's maximum scan score.
- Test: 100 independent transition seeds (2000–2099) and 100 independent no-transition seeds (3000–3099) at each noise level.
- Test seeds are not used to choose thresholds.

The residual is observed output XOR the fixed visible-input prediction. In this deliberately restricted test, a hidden link causes the residual on its target channel to follow the hidden bit; an unlinked channel contains only measurement noise.

## Results

| Noise | Calibrated threshold | Transition detection | Stable false alarms | Mean delay after change | Mean absolute change-point error |
|---:|---:|---:|---:|---:|---:|
| 0% | 0.2702 | 100/100 | 0/100 | 34.43 steps | 6.35 steps |
| 1% | 0.2734 | 100/100 | 0/100 | 35.13 steps | 6.85 steps |
| 3% | 0.2535 | 99/100 | 1/100 | 33.29 steps | 5.96 steps |

At 3% noise, one transition run crossed the threshold before its true transition; one stable run also produced a false alarm. The remaining 99 transition runs were detected after the change. Mean detection delay is measured from the true transition to the first threshold crossing. Change-point error uses the midpoint of the detection window as the estimated transition location.

The detected target was channel 0 or channel 3, consistent with the two sides of the link transition. The scan identifies that the residual pattern changed; it does not independently reconstruct an arbitrary hidden graph.

## Interpretation

1. **Supported in this testbed:** a change in the hidden influence link can be detected from observed residuals without being given the transition time.
2. **Timing:** with a 60-step window and 10-step stride, detection occurred about 33–35 steps after the transition. The estimated transition midpoint was within about 6–7 steps on average in detected runs.
3. **False alarms:** none in 100 stable test runs at 0% and 1% noise; one in 100 at 3% noise. These are finite test counts, not guarantees of future false-alarm rates.
4. **Major limitation:** the visible baseline mechanism is supplied to the experimenter and residuals are formed using it. This is not blind discovery of every visible and hidden mechanism.
5. **Major limitation:** only one hidden bit and one link relocation (target 0 to target 3) are tested. Multiple hidden variables, simultaneous link changes, changing visible rules, adversarial noise, and observationally silent structural changes remain untested.
6. **No claim of universal prediction:** the result demonstrates detection and approximate localization for this synthetic mechanism family only.

## Reproduction

Run:

    python omega_hidden_link_transition_015.py

The script writes OMEGA_015_RESULTS.json with thresholds and per-noise metrics.

## Decision

**Ω-015: LIMITED SUPPORT.** The experiment supports the feasibility of detecting a particular hidden influence-link relocation from observable residual changes. It does not establish general hidden-structure reconstruction. Next, remove the supplied visible baseline mechanism and test whether it can be learned from data without leaking the transition time.
