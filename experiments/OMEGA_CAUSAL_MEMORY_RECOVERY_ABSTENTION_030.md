# Ω-030 — Causal Memory Recovery and Abstention

**Status:** executed synthetic test; 50 repetitions per condition.  
**Question:** Can a distributed event graph detect contradictions, use surviving causal anchors around a memory gap, and abstain when the evidence does not determine a unique global history?

## Method

Four nodes each hold 100 local event records. Local predecessor links form chains; sparse cross-node dependencies add causal relations. The inference stage receives event IDs and edges only, never timestamps.

Three preregistered conditions:
1. **Partial history:** remove 30 consecutive records from node 2. Test whether surviving boundary anchors bracket the gap. Do not invent missing payloads.
2. **Contradiction:** inject a reverse edge against an existing local predecessor edge. Detect the resulting directed cycle.
3. **Insufficient evidence:** remove cross-node links and break a local chain. Count disconnected components and refuse to claim a unique global order.

## Executed results

Each condition was run 50 times.

| Condition | Consistent observed graph | Key result |
|---|---:|---|
| Partial history | 50/50 | Gap bounded by surviving boundary anchors in 50/50; missing payloads recovered 0/50; abstained on payload recovery 50/50 |
| Contradiction | 0/50 | Directed cycle detected 50/50; abstained on global order 50/50 |
| Insufficient evidence | 50/50 | Mean 44 disconnected components; abstained on unique global order 50/50 |

## Interpretation

- A gap can be located between surviving anchors without recovering the missing event contents.
- A contradictory causal edge can be detected as a cycle in the directed graph.
- A graph can be internally consistent while still failing to determine one global total order. Consistency is not completeness.
- Abstention is a required system behavior: where evidence is insufficient, the system must preserve uncertainty rather than fabricate history.

## Limits

This is a synthetic graph-logic test. It does not demonstrate physical time emergence, semantic memory repair, or recovery of lost event payloads. The graph generator supplies a valid causal structure; the experiment tests limited inference behavior over damaged observations.

## Reproduction

```bash
python experiments/omega_causal_memory_recovery_abstention_030.py
```
