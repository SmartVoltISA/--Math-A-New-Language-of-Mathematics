# Ω-019 — Blind Visible-Graph Recovery Under Latent Variables and Regime Changes

**Status:** executed locally; exploratory synthetic benchmark; partial/negative result.

## Question

Can a learner recover an unknown observed graph when two latent binary variables also influence outputs, and when the system may undergo state, link, rule, or simultaneous changes?

## Design

- 5 observed binary input/output channels; 2 hidden binary state channels.
- Each observed output has 1–2 randomly selected observed parents, unknown to the learner.
- Each output has a random Boolean truth table with every selected input essential.
- Some outputs are additionally XOR-influenced by a hidden state.
- Hidden state evolves autonomously as a two-state Markov process.
- State-change condition: hidden-state flip probability changes from 0.04 to 0.30.
- Link-change condition: a hidden influence is removed from one output and added to another.
- Rule-change condition: one output's Boolean truth table is replaced.
- Combo condition: state dynamics, a hidden link, and a visible rule all change in the same regime transition.
- Transition time is randomized between steps 800 and 1000.
- Measurement noise: 2%; missing outputs: 5%.
- Learner sees only observed inputs and partially observed outputs. It is not given hidden states, true graph, change time, or change class.
- Learner enumerates observed parent sets of size 0–2, fits empirical Boolean truth tables, and selects the best held-out validation score with a small complexity penalty.
- 50 independent seeds per condition. Pre-change evaluation window: 250–650. Post-change evaluation window: 1100–1500.

## Results

| Condition | Exact parent-set recovery before | Exact parent-set recovery after | Mean validation accuracy before | Mean validation accuracy after |
|---|---:|---:|---:|---:|
| Stable | 66.4% | 59.6% | 78.0% | 77.0% |
| State change | 66.4% | 52.4% | 78.0% | 75.8% |
| Link change | 66.4% | 71.6% | 78.0% | 81.5% |
| Rule change | 66.4% | 64.0% | 78.4% | 77.7% |
| Simultaneous combo | 66.4% | 64.4% | 78.4% | 80.6% |

Rates are averages across 50 systems × 5 target nodes. Exact parent-set recovery requires the entire inferred parent set for a target to match the generator's visible parent set.

## Interpretation

1. **Structural recovery is incomplete even before any change.** Only 66.4% of target parent sets were exactly recovered on average in the pre-change window.
2. **Prediction is materially better than exact graph recovery.** Mean validation accuracy is around 77–78%, despite many incorrect parent sets. A model can predict reasonably while telling the wrong structural story.
3. **Latent influences create ambiguity.** Hidden variables can make an observed parent set appear predictive, obscure a true visible dependency, or alter validation accuracy without a unique graph interpretation.
4. **The post-change numbers are not proof of change detection.** The pre/post windows are chosen by the evaluator using the true change interval. This evaluates blind graph fitting under different regimes, not an online detector that independently finds the transition.
5. **No latent graph is reconstructed.** The learner does not estimate the number, identity, or internal dynamics of hidden nodes.
6. **The simultaneous-change case is not reliably decomposed.** Parent-set fitting alone cannot tell which of state, link, and rule changed.

## Decision

**Ω-019: PARTIAL / NEGATIVE SUPPORT.** Prediction from observed data does not guarantee correct structural recovery under latent influences. This experiment does not support a claim that the learner can independently identify all hidden changes. Next, add calibrated abstention and interventions designed to distinguish observationally equivalent graph candidates.

## Reproduction

Run: python omega_blind_graph_recovery_latent_regimes_019.py

The script writes OMEGA_019_RESULTS.json with per-condition metrics.
