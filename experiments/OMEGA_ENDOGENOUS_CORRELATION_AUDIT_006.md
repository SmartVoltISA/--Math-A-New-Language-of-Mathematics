# Ω-Math — Endogenous Correlation Audit 006

**Date:** 2026-12-19  
**Status:** PASS — 40-seed simulation; all five preregistered checks passed  
**Scope:** finite synthetic binary network; not a physical or universal claim.

## Question

Can correlated activity emerge from initially independent random binary states through local interaction and retained interaction history, without supplied prototypes, group labels, or correlated input signals?

## Initial conditions

- 48 nodes.
- Each node begins in an independently sampled binary state, represented as -1 or +1.
- Undirected random graph; each possible edge is independently present with probability 0.12.
- Every present edge begins with weight 0.20.
- No node types, group labels, activity prototypes, or pre-existing correlated signals are supplied.
- 40 independent random seeds per condition; 5,000 asynchronous node updates per run.

## Local dynamics

At each update:
1. Select one node uniformly at random.
2. Compute its weighted local field from current neighbor states.
3. In the interaction conditions, update the node state stochastically using a logistic response to that field, with beta 2.2.
4. In the adaptive-memory condition, update each incident edge weight: add 0.020 when the updated node and neighbor agree; subtract 0.005 when they disagree; clip weights to [0.01, 1.00].

No labels or global state are used by the update rule.

## Controls

- **Adaptive memory:** local interaction plus state-dependent edge-weight memory.
- **Fixed interaction:** same local stochastic interaction, but all edge weights remain fixed at 0.20.
- **Uncoupled null:** nodes are independently randomized; there is no interaction or adaptive memory.

## Executed results

Mean ± sample standard deviation over 40 seeds:

| Metric | Adaptive memory | Fixed interaction | Uncoupled null |
|---|---:|---:|---:|
| Absolute magnetization | 0.959 ± 0.163 | 0.509 ± 0.231 | 0.124 ± 0.088 |
| Same-state fraction on edges | **0.987 ± 0.051** | 0.725 ± 0.099 | 0.508 ± 0.047 |
| Mean edge weight | 0.989 ± 0.050 | 0.200 | 0.200 |
| Weight on same-state edges | **0.999 ± 0.005** | 0.200 | 0.200 |
| Weight on different-state edges | 0.152 ± 0.354 | 0.200 | 0.200 |
| Mean number of edges | 135.1 | 135.1 | 135.1 |

All five preregistered checks passed:
1. Adaptive memory produced at least 0.20 more same-state edge correlation than the uncoupled null.
2. Adaptive memory exceeded fixed interaction by at least 0.10.
3. Same-state edges had higher retained weights than different-state edges.
4. The uncoupled null remained near 0.5 edge agreement.
5. The graph edge count was conserved across conditions for each seed.

## Interpretation

**Positive result:** correlation was generated from initially independent random binary states by local interaction. Retained interaction history amplified the effect: adaptive memory produced substantially stronger edge agreement than fixed interaction, while the uncoupled null remained near chance.

**Critical qualification:** the dominant outcome was near-global consensus (mean absolute magnetization 0.959), not the spontaneous formation of multiple balanced communities or distinct semantic roles. This is an ordered collective state, not evidence that entity/relation categories have emerged.

The mechanism is therefore narrower than “structure from nothing”:

`random binary state + random connectivity + local coupling + retained history → endogenous correlation and collective order`

The network is not information-free: its interaction rule, graph, stochastic update law, and memory rule are specified in advance. This experiment tests whether those rules can generate correlation without preloaded correlated signals.

## Decision

Register the local interaction + adaptive memory mechanism as supported in this finite synthetic model.

Do not claim:
- emergence of semantic entity/relation roles;
- spontaneous multi-class taxonomy;
- a universal law of nature;
- self-organization without any prior rules or constraints.

## Next falsification step

Sweep interaction strength, memory gain/decay, and noise over a preregistered parameter grid. Determine whether the result is robust, whether consensus is the only attractor, and whether a non-consensus multi-community regime exists without injecting group labels or asymmetric node identities.

## Reproduction

```bash
python experiments/omega_endogenous_correlation_audit_006.py
```
