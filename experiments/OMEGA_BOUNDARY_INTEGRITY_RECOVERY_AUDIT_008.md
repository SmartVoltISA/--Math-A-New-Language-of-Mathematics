# Ω-Math — Boundary Integrity and Recovery Audit 008

**Date:** 2026-12-19  
**Status:** PASS — 30-seed comparison across three coupling regimes  
**Scope:** finite synthetic model; no universal or ontological claim.

## Question

Can two internally organized modules exchange information while retaining distinct internal states? What happens when cross-boundary information directly overwrites the internal state? Can local state similarity support recovery after structural damage?

## Model

- 80 nodes, arranged initially into two modules of 40.
- Each module starts as a connected random graph with intra-module edge probability 0.16.
- Each module starts with an opposing binary core state; 10% of node states are flipped initially.
- The modules are connected by either 40 boundary edges (dense boundary) or 8 boundary edges (sparse boundary).
- Each run executes 5,000 update attempts; 30 independent seeds per regime.
- Within-module updates use local majority dynamics.
- Boundary events transmit the source node's core bit into the receiver's interface memory.
- In direct-coupling regimes, the received bit also overwrites the receiver's core with probability 1.
- In interface-only mode, the core is not overwritten by cross-boundary messages.
- After dynamics, 20% of intra-module edges are deleted.
- Repair then reconnects randomly selected nodes to nodes with matching current core bits. The repair rule receives neither module labels nor the deleted-edge list.

The two modules are supplied as initial conditions. This experiment tests preservation and recovery, not spontaneous discovery of modules from a blank or random network.

## Executed results

Means over 30 independent seeds:

| Metric | Interface only, dense boundary | Direct coupling, dense boundary | Direct coupling, sparse boundary |
|---|---:|---:|---:|
| Core partition accuracy | **1.000** | 0.500 | 0.927 |
| Difference between module mean states | **1.000** | 0.000 | 0.854 |
| Cross-boundary messages | 2,507.0 | 2,507.0 | 1,253.8 |
| Module 0 components after damage | 1.233 | 1.233 | 1.233 |
| Module 1 components after damage | 1.100 | 1.100 | 1.000 |
| Module 0 components after repair | **1.000** | 1.167 | 1.033 |
| Module 1 components after repair | **1.033** | 1.033 | 1.000 |
| Cross-module edges after repair | 40.0 | 65.5 | 15.2 |

The interface-only regime sent approximately 2,507 messages while preserving complete separation of the two core-state patterns. Under dense direct coupling, the two module states converged to the same state (zero divergence). Sparse direct coupling preserved much, but not all, of the distinction.

In the interface-only regime, the number of connected components within module 0 decreased from 1.233 after damage to 1.000 after repair on average. For module 1 it decreased from 1.100 to 1.033.

The repair heuristic restored the mean edge count to its initial value, but did not restore the exact original topology. It also introduced some cross-module edges in the direct-coupling regimes.

## Acceptance checks

All five programmed checks passed:
- interface-only communication preserves distinct core states;
- dense direct coupling erodes the distinction;
- cross-boundary messages are actually transmitted;
- state-similarity repair reduces internal fragmentation in the interface-only condition;
- repair does not use hidden module labels or the removed-edge list.

## Interpretation

### 1. Communication and state fusion are not the same operation

The interface-only condition demonstrates that information can cross a boundary without forcing the receiving module's core state to become identical to the sender's state.

### 2. Strong direct coupling can erase distinctions

When boundary messages overwrite core state, dense cross-boundary interaction causes the two initially distinct modules to converge. Sparse coupling preserves more distinction.

### 3. Recovery is possible but incomplete

A repair heuristic based only on current bit similarity reduced internal fragmentation in the interface-only condition. It did not reconstruct the original graph exactly. This is evidence for partial structural recovery in this model, not proof of autonomous restoration in general.

## Decision

The experiment supports a limited design hypothesis:

**A system can separate its internal state from its exchange interface. The coupling strength between interface and core influences whether interaction preserves or erases internal distinctions.**

Candidate cycle:

`internal state → interface encoding → cross-boundary exchange → local integration → structural feedback`

Do not treat this as a universal law. The modules and their initial distinction were supplied. A further experiment should test whether the interface/core separation itself can be learned or selected rather than explicitly built into the model.

## Reproduction

```bash
python experiments/omega_boundary_integrity_recovery_audit_008.py
```
