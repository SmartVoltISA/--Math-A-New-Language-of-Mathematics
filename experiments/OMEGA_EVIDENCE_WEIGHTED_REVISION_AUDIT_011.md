# Ω-Math — Evidence-Weighted Revision Audit 011

**Date:** 2026-12-20  
**Status:** PASS — 100-seed sustained-change and transient-burst comparison  
**Scope:** finite synthetic evidence-revision model; not a universal claim.

## Question

Can a system revise previously accepted knowledge when the environment changes persistently, while resisting a short coherent disturbance?

## Design

- Binary hypotheses A and B.
- 1,500 observations per run; 100 independent seeds per condition.
- Observation accuracy is 90%.
- Sustained-change scenario: A for observations 0–499, B for 500–999, then A for 1000–1499.
- Transient-burst control: A throughout, except a 30-observation B burst from 700 through 729.
- Three policies:
  1. **Fixed:** never revises the original hypothesis.
  2. **Naive:** changes the accepted hypothesis after one contradictory observation.
  3. **Evidence-weighted:** accumulates a candidate separately, requires at least 40 net supporting observations and a likelihood-ratio threshold of 100, and lets contradictory observations reduce candidate support.

The candidate rule is a specified heuristic. It is not claimed to be a fully calibrated Bayesian posterior or a general-purpose truth detector.

## Executed results

Mean phase accuracy over 100 seeds:

### Sustained environment change A → B → A

| Policy | A first phase | B changed phase | A return phase | Mean revisions |
|---|---:|---:|---:|---:|
| Fixed | 1.000 | 0.000 | 1.000 | 0.00 |
| Naive | 0.901 | 0.901 | 0.898 | 272.45 |
| Evidence-weighted | **1.000** | **0.902** | **0.902** | **2.00** |

The evidence-weighted policy changed accepted knowledge twice on average: once for the sustained B regime and once when A returned. The fixed policy could not follow B. The naive policy revised hundreds of times due to individual noisy observations.

### Transient 30-observation B burst while A remains true

| Policy | Before burst | During burst | After burst | Mean revisions | False promotions |
|---|---:|---:|---:|---:|---:|
| Fixed | 1.000 | 0.000 | 1.000 | 0.00 | 0 |
| Naive | 0.901 | 0.896 | 0.899 | 272.59 | 26,635 |
| Evidence-weighted | **1.000** | **0.000** | **1.000** | **0.00** | **0** |

The fixed and evidence-weighted policies retain A during the short disturbance. The naive policy repeatedly changes state, including many false revisions outside the burst due to noisy observations.

## Acceptance checks

All five checks passed:
- fixed memory fails to adapt during sustained environmental change;
- naive policy makes many unnecessary revisions;
- evidence-weighted policy adapts to sustained change;
- evidence-weighted policy rejects the short transient burst in all 100 runs;
- evidence-weighted policy tracks the return to A.

## Interpretation

The tested mechanism separates:
- **accepted knowledge** — current working hypothesis;
- **contradictory evidence** — observations that challenge it;
- **candidate knowledge** — a possible replacement not yet accepted;
- **revision threshold** — a minimum persistence/evidence requirement;
- **revision history** — the fact and timing of accepted changes.

The central result is a stability/adaptability tradeoff. A fixed belief cannot follow real change. Immediate revision is too sensitive to noise. A candidate with accumulated evidence can respond to a sustained change while ignoring this particular short burst.

## Limitations

- The environment is binary and its true state is known to the evaluator.
- Observation reliability is fixed at 90%.
- The transient burst lasts 30 observations; a longer or more structured disturbance may pass the threshold.
- The rule uses a chosen threshold of 40 net supporting observations and likelihood-ratio threshold 100. These are parameters, not universal constants.
- This does not establish how to identify truth in arbitrary real-world domains. Independent evidence sources, source reliability, dependency between observations, and adversarial evidence remain untested.

## Decision

Retain this as a candidate Ω/SPACE memory principle:

**Accepted knowledge should be stable, revisable, and accompanied by provenance and a history of why it was changed.**

Do not permanently delete superseded knowledge. Preserve prior versions, supporting observations, contradiction history, and the reason for promotion or demotion.

No canonical Ω-Math v0.9 definitions are changed.

## Reproduction

```bash
python experiments/omega_evidence_weighted_revision_audit_011.py
```
