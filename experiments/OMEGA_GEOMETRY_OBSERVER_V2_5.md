# Ω-GEOMETRY Observer v2.5 — mixed mechanisms and model-boundary stress
Date: 2027-01-01

## Scope and protocol
Synthetic prototype testing weak effects, pairwise mixtures, correlated noise, covariance mismatch, and an out-of-family mechanism. Eight observers, three projected coordinates each; effect strengths sampled from {0.25, 0.5, 1.0}. Candidate mean models: state change, common gain, nonlinear response, observer-local bias, and all pairwise combinations. BIC selection; fixed ambiguity margin 2.0 and fixed residual-adequacy threshold 2.5. The classifier receives nominal diagonal covariance while generated noise may be correlated or have 1.8x covariance mismatch.

Two independent seeds, 300 trials per class each: development 20270125 and held-out 20270126. No threshold tuning on held-out data. Ten basic deterministic H0 checks passed.

## Held-out results (seed 20270126; 300 trials/class)
- H0: H0 83; INSUFFICIENT_EVIDENCE 166; remaining outcomes 51.
- STATE_CHANGE: STATE_CHANGE 104; INSUFFICIENT_EVIDENCE 142; MODEL_INADEQUATE 4; remaining 50.
- COMMON_GAIN: INSUFFICIENT_EVIDENCE 174; H0 35; COMMON_GAIN 44; MODEL_INADEQUATE 4; remaining 43.
- NONLINEAR_RESPONSE: INSUFFICIENT_EVIDENCE 191; H0 42; NONLINEAR_RESPONSE 30; MODEL_INADEQUATE 3; remaining 34.
- LOCAL_OBSERVER_FAULT: INSUFFICIENT_EVIDENCE 151; H0 80; MODEL_INADEQUATE 44; LOCAL_OBSERVER_FAULT 4; remaining 21.
- NOISE_INFLATION: INSUFFICIENT_EVIDENCE 180; MODEL_INADEQUATE 50; H0 36; NOISE_INFLATION 12; remaining 22.
- MIX_STATE_GAIN: INSUFFICIENT_EVIDENCE 139; MIXED_STATE_CHANGE_COMMON_GAIN 78; STATE_CHANGE 44; MODEL_INADEQUATE 3; remaining 36.
- MIX_LOCAL_NOISE: INSUFFICIENT_EVIDENCE 177; MODEL_INADEQUATE 74; H0 18; remaining 31.
- UNMODELLED: INSUFFICIENT_EVIDENCE 175; MODEL_INADEQUATE 82; H0 33; remaining 10.

## Interpretation
The prototype fails the robustness gate. Abstention is high (roughly 47–85% across classes). Mixed recovery is partial: the intended state-change + gain pair is selected in 78/300 trials, while 139/300 abstain and 44/300 are classified as state change alone. Local observer fault and noise inflation are poorly separated. The deliberately unmodelled mechanism is flagged MODEL_INADEQUATE in only 82/300 trials and is accepted as H0 in 33/300; open-set rejection is not dependable.

The noise-inflation branch is heuristic, not a calibrated covariance likelihood. Correlated noise and covariance mismatch are confounded with mean mechanisms because only nominal diagonal whitening is supplied to the classifier. Thresholds are provisional; no calibration curve or statistical error guarantee is established. The remaining outcomes in each bullet are distributed among other named model classes; they are not silently counted as correct.

## Decision
**v2.5 does not pass.** It is a useful failure report and prototype harness, not a validated diagnostic system. Do not use for real sensor decisions or promote as a production Ω-CORE component.

## Next work
1. Separate mean-mechanism identification from covariance/noise identification.
2. Fit an explicit covariance model supporting off-diagonal structure and covariance uncertainty.
3. Use a dedicated calibration split, lock thresholds, then run a larger held-out campaign.
4. Publish full confusion matrices, classwise precision/recall, selective risk versus coverage, and confidence intervals.
5. Add negative controls and adversarially overlapping mechanisms.
