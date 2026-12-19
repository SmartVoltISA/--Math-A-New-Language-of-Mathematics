# Ω-Math — Adaptive Binary Community Audit 007

**Date:** 2026-12-19  
**Status:** PASS — 12-seed regime comparison and mutation controls executed  
**Scope:** finite adaptive-voter simulation; not a universal or novel-law claim.

## Question

Can multiple internally coherent communities form from random binary states and a random connected network, without externally supplied group labels or target communities?

## Model

This is an adaptive voter model.

- 80 nodes begin in one connected Erdős–Rényi random graph (edge probability 0.08).
- Each node begins with an independent random bit, 0 or 1.
- At each update, a discordant edge (endpoints with different bits) is selected.
- With probability p_rewire, one endpoint disconnects and reconnects to a non-neighbor with the same current bit.
- Otherwise, one endpoint copies the other endpoint's bit.
- Optional mutation flips a randomly selected node bit.
- 12 independent seeds are run per regime, each for 12,000 updates.
- Edge count is conserved. No hidden labels, group prototypes, or desired partition are provided to the dynamics.

This is an adaptive voter model, a known family of adaptive network dynamics. The experiment tests its behavior under this concrete implementation and parameterization; it does not claim invention of the general mechanism.

## Executed results

Means over 12 independent runs:

| Regime | Components | Largest component | Component purity | Minority-bit fraction |
|---|---:|---:|---:|---:|
| Copy only, p=0 | 1.00 | 80.0 | 0.996 | 0.004 |
| Mixed, p=0.25 | 1.08 | 79.9 | 0.929 | 0.071 |
| Mixed, p=0.50 | 1.17 | 79.4 | 0.778 | 0.229 |
| Rewiring dominant, p=0.75 | **2.17** | **46.3** | **1.000** | **0.420** |
| p=0.75, mutation=0.0002 | 1.75 | 54.5 | 0.894 | 0.425 |
| p=0.75, mutation=0.001 | 1.25 | 75.3 | 0.645 | 0.412 |

Mean initial and final edge counts were both 254.5 in every regime.

## Acceptance checks

All five programmed checks passed:
- edge count conserved in every regime;
- rewiring-dominant dynamics produce more than one component on average;
- nontrivial components are internally state-pure in the no-mutation regime;
- copy-only dynamics retain one connected component;
- lower mutation retains greater component purity than higher mutation.

## Interpretation

### 1. Consensus and plural organization are different dynamical regimes

With copying alone, the connected network converges almost completely to one state. Diversity disappears.

When rewiring dominates, disagreement is more often resolved by changing the network than by changing the node's state. The graph fragments into multiple components, and each nontrivial component becomes internally homogeneous. The minority state remains present at the network level.

This is a concrete example of **plural organization**: multiple internally consistent components coexist without a preassigned group map.

### 2. Noise weakens the organization

Mutation at 0.0002 reduces component purity to about 0.894; at 0.001 it falls to about 0.645 and the mean number of components approaches one. The structure is therefore not immune to perturbation.

### 3. What has and has not emerged

Observed:
- binary states;
- local interaction;
- adaptive relation changes;
- fragmentation into multiple coherent components;
- a regime transition from global consensus toward plural components as rewiring probability increases.

Not established:
- semantic entity/relation roles;
- autonomous creation of the update rule;
- universal stability or a universal law;
- emergence from a system without any initial distinctions. Initial bits and a rewiring/copying rule are present.

## Decision

The finite experiment supports this limited chain:

`random binary distinctions + local copying/rewiring → consensus or plural components, depending on the balance`

A candidate Ω principle is that **the balance between changing internal state and changing relations controls whether a network converges or preserves multiple coherent components**.

This should remain a hypothesis until tested over broader sizes, graph densities, update rules, noise levels, and independent implementations.

## Reproduction

```bash
python experiments/omega_adaptive_binary_community_audit_007.py
```
