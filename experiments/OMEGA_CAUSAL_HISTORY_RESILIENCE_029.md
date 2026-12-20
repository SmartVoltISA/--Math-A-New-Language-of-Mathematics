# Ω-029 — Causal-History Resilience

**Status:** EXECUTED — synthetic experiment, 20 seeds per condition  
**Question:** Can a distributed network retain a consistent causal order when messages are lost, event records are damaged, and one node is temporarily offline?

## Design

Four asynchronous event-generating nodes form a directed communication ring. Each event stores:
- its node identity;
- a link to the preceding event on that node;
- any remote event messages received before it.

The simulator uses hidden scheduler time to generate events and message delivery. The recovery/evaluation layer receives only event IDs and causal links, never timestamps.

Node 2 is unavailable during a simulator interval. Message loss and record deletion are varied factorially. Memory damage means event records are deleted; this is not semantic corruption of retained records.

## Results

20 runs per condition:

| Condition | Acyclic runs | Mean retained records | Mean retained causal edges | Mean undirected components |
|---|---:|---:|---:|---:|
| Clean | 20/20 | 2400 | 4777.4 | 1.00 |
| 15% message loss | 20/20 | 2400 | 4422.9 | 1.00 |
| 10% memory record damage | 20/20 | 2160 | 3870.9 | 2.55 |
| Combined 15% message loss + 10% record damage | 20/20 | 2160 | 3584.2 | 4.80 |
| Severe 30% message loss + 25% record damage | 20/20 | 1800 | 2294.9 | 52.05 |

All surviving causal graphs were acyclic and every retained event could be included in a topological ordering.

## Interpretation

**Supported in this synthetic setup:**
- Causal order among retained records remains internally consistent under the tested message-loss and record-deletion conditions.
- Message loss reduces cross-node causal links.
- Deleting event records fragments the surviving causal graph; combined damage increases fragmentation.
- A topological ordering can be reconstructed without timestamp fields.

**Not supported:**
- Exact reconstruction of deleted event content or missing causal links.
- Recovery of absolute elapsed time.
- A claim that memory creates physical time.
- A claim that the network can distinguish a globally stopped system from total observation failure.

A topological ordering is not a unique total chronology: independent events may remain unordered. The graph encodes a partial causal order.

## Important methodological limitation

The hidden simulator clock is used to generate asynchronous events and determine message delivery. It is not supplied to the recovery layer. Thus this is not a clock-free physical universe; it is a test of timestamp-free causal reconstruction from stored relations.

## Reproduction

```bash
python experiments/omega_causal_history_resilience_029.py
```
