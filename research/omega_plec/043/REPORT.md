# Ω/PLEC 043 — Adaptive strategy selection under changing conditions

## Design
- Seed: 43043; 600 synthetic systems; 160 steps/system; 768,000 policy-step records.
- Regimes: CLEAN_FAMILIAR, NOISY_FAMILIAR, NOVEL_COMPOSITION, MISLEADING_ANALOGY, CORRELATED_FAILURE, HIGH_AMBIGUITY.
- Strategies: SINGLE_MECHANISM, MULTI_EVIDENCE, RECOMBINE_MEMORY, LEARN_NEW, ABSTAIN.
- Policies: fixed single strategy baselines, static mixture, adaptive context policy, and oracle upper bound.
- Adaptive policy sees only noisy observable features: channel agreement, disagreement/noise, known-mechanism coverage, analogy similarity. It does not see the true regime.
- Regime labels are retained only for audit/scoring.
- Utility profiles are explicit simulator assumptions, not empirical measurements.
- Regime transitions occur stochastically with persistence.

## Overall policy summary

| Policy | Mean utility |
|---|---:|
| ADAPTIVE_CONTEXT | 0.6605 |
| FIXED_ABSTAIN | 0.4688 |
| FIXED_LEARN_NEW | 0.6795 |
| FIXED_MULTI | 0.6551 |
| FIXED_RECOMBINE | 0.6873 |
| FIXED_SINGLE | 0.4819 |
| ORACLE_UPPER_BOUND | 0.7541 |
| STATIC_MIXTURE | 0.6141 |

## Context classification accuracy
- Adaptive inferred-regime accuracy: 0.3837.

## Regime-specific results

| Regime | Adaptive | Fixed recombine | Fixed learn-new | Fixed multi | Fixed abstain |
|---|---:|---:|---:|---:|---:|
| CLEAN_FAMILIAR | 0.8775 | 0.8783 | 0.7392 | 0.8593 | 0.3001 |
| CORRELATED_FAILURE | 0.5847 | 0.6207 | 0.5998 | 0.5500 | 0.4996 |
| HIGH_AMBIGUITY | 0.5502 | 0.5197 | 0.5400 | 0.4802 | 0.6805 |
| MISLEADING_ANALOGY | 0.6918 | 0.6596 | 0.7007 | 0.7202 | 0.5199 |
| NOISY_FAMILIAR | 0.5479 | 0.7595 | 0.6301 | 0.7005 | 0.4201 |
| NOVEL_COMPOSITION | 0.7011 | 0.6820 | 0.8591 | 0.6185 | 0.3992 |

## Paired contrasts: adaptive minus fixed baselines (95% bootstrap CI)

| Baseline | Difference | 95% CI |
|---|---:|---:|
| FIXED_SINGLE | +0.1786 | [0.1743, 0.1829] |
| FIXED_MULTI | +0.0054 | [0.0024, 0.0082] |
| FIXED_RECOMBINE | -0.0268 | [-0.0301, -0.0237] |
| FIXED_LEARN_NEW | -0.0190 | [-0.0222, -0.0157] |
| FIXED_ABSTAIN | +0.1917 | [0.1840, 0.1993] |
| STATIC_MIXTURE | +0.0464 | [0.0439, 0.0489] |

## Adaptive strategy selections
- CLEAN_FAMILIAR → RECOMBINE_MEMORY: 22,028
- CORRELATED_FAILURE → RECOMBINE_MEMORY: 20,270
- HIGH_AMBIGUITY → ABSTAIN: 13,856
- MISLEADING_ANALOGY → MULTI_EVIDENCE: 27,780
- NOISY_FAMILIAR → RECOMBINE_MEMORY: 144
- NOVEL_COMPOSITION → LEARN_NEW: 11,922

## Held-out seed subset
- First 120 systems: adaptive utility 0.6626; fixed recombine 0.6905; fixed learn-new 0.6836; oracle 0.7556.

## Limitations
- This is a synthetic policy-selection test. Utility profiles and context cues are hand-designed.
- The adaptive policy is a fixed transparent heuristic, not a learned autonomous controller.
- Oracle upper bound sees the hidden regime and is not an implementable baseline.
- Context accuracy is imperfect (0.3837); misclassification is expected under overlapping/noisy cues.
- Held-out systems are a seed-based replication subset, not external validation.
- Main result: this first adaptive heuristic did not beat the best fixed specialized policies. It did beat a static mixture and several weaker fixed baselines, but needs a better context estimator or online adaptation.
- Next: learn the context-to-strategy mapping on a training segment, validate separately, then test online adaptation without access to hidden regime labels.
