# Ω-017 — Distinguishing State, Link, and Rule Changes

**Status:** executed locally; synthetic experiment; limited support.

## Research question

Can an observer distinguish three different kinds of change from binary observations?

1. **State change:** the hidden variable remains connected to the same output, but its own transition dynamics change.
2. **Link change:** the hidden variable's influence moves from one output channel to another.
3. **Rule change:** the visible Boolean truth table of one output changes.

## Experimental design

- Four observed binary input channels and one hidden binary state.
- 1,400 steps per system; 1% independent output measurement noise.
- The hidden state is an autonomous two-state Markov process. Its flip probability is 0.03 in the ordinary regime and 0.40 after the change in the state-change condition.
- In the link-change condition, the hidden state stops influencing output 0 and starts influencing output 2.
- In the rule-change condition, output 2 receives a different Boolean truth table after the change.
- The visible input parent pairs are fixed by the synthetic generator. The learner is not given their truth tables; it estimates them from the first 400 training observations.
- The evaluation compares 300-step windows immediately before and after the change.
- Calibration uses 200 independent stable systems (seeds 1000–1199).
- Testing uses 400 independent systems per condition (seeds 3000–3399).
- Calibration and test seeds are disjoint.
- Classification uses two feature families: residual autocorrelation change by output channel, and residual error-rate change by output channel.
- Thresholds are set from the 99th percentile of stable calibration data. If a signature does not match a calibrated pattern, the classifier abstains.

**Important scope restriction:** the evaluation windows are aligned to the known change point at step 700. This experiment tests discrimination between change types, not blind online localization of an unknown change point.

## Calibrated thresholds

- Maximum absolute autocorrelation shift: 0.3478278.
- Absolute residual error-rate shift for output channel 2: 0.0233667.

## Results

| True condition | Correct class | Abstained | Incorrect class |
|---|---:|---:|---:|
| Hidden-state dynamics change | 299/400 (74.75%) | 101/400 | 0 |
| Hidden influence link moves | 303/400 (75.75%) | 97/400 | 0 |
| Visible rule changes | 396/400 (99.00%) | 4/400 | 0 |
| Stable control | 0 false positives / 400 | 400/400 | 0 |

The classifier did not confuse one change class with another in this test set. Its main failure mode was abstention, especially for state and link changes.

## Interpretation

1. **Supported in this synthetic regime:** the three change types can produce distinguishable residual signatures.
2. **State vs. link:** state changes alter temporal persistence in the already affected output. Link relocation produces a paired signature: persistence falls in the old target and rises in the new target.
3. **Rule changes:** a changed visible truth table produces a large increase in prediction residuals without the corresponding autocorrelation relocation signature; this was the easiest class in this setup.
4. **Abstention is meaningful:** 24–25% of state/link test cases were not classified. The system did not force a confident answer where its signature test was inconclusive.
5. **No false positives in 400 stable test systems** is encouraging but does not prove a zero false-positive rate in general.
6. **Major limitations:** one hidden state, four observed channels, fixed visible parent pairs, one link relocation, one rule change, one noise level, and windows aligned to the known change point. The learner does not infer arbitrary graph topology, hidden-state count, or unknown transition time.
7. **No universal claim:** the experiment is a controlled feasibility test, not a general solution to latent-variable causal discovery.

## Reproduction

Run:

    python omega_hidden_state_link_rule_discrimination_017.py

The script writes OMEGA_017_RESULTS.json with thresholds and per-condition metrics.

## Decision

**Ω-017: PARTIAL SUPPORT.** The experiment shows that state, link, and visible-rule changes can be separated by distinct signatures in this deliberately controlled system. The next test must remove the known change-point alignment, randomize the transition time, and make the learner locate the change online before assigning a change type.
