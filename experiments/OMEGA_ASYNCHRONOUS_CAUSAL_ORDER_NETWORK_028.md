# Ω-028 — Asynchronous Causal Order in a Network

**Status:** EXECUTED — 30 synthetic seeds  
**Question:** Can a network of mutually connected processes recover a consistent causal order without supplying a common clock or selecting one process as a rate reference?

## Design

Three independent event-generating processes form a directed communication ring. Each event is sent to the next process. A receiver records a causal dependency when it next processes an event after message delivery.

The estimator receives only event identifiers and dependency edges. It receives no timestamps, elapsed durations, or shared step counter. Hidden simulator time is used solely to generate the event schedule and message delivery.

Process 1 is paused during a hidden simulator interval. The inference stage is not told the pause boundaries.

## Preregistered checks

1. Run 30 deterministic seeds.
2. Construct the directed causal dependency graph.
3. Check whether the graph is acyclic.
4. Count events and causal edges.
5. Confirm that process 1 generates no events during its simulated pause.

## Executed results

- Runs: **30**
- Runs with acyclic causal graphs: **30/30**
- Mean events per run: **14,268.7**
- Mean causal edges per run: **14,256.3**
- Process-1 events during pause, across all runs: **0**

## Interpretation

**Supported:** In this synthetic communication model, a network can represent a consistent causal partial order using message dependencies, without timestamps being provided to the inference stage and without one process serving as the explicit rate reference.

**Supported:** The hidden pause is reflected as an absence of events from the paused process while other processes continue generating events.

**Not supported:** The experiment does not establish absolute elapsed time, a unique total ordering of all events, or that physical time emerges from memory. Events with no causal path between them are concurrent/undetermined by this relation structure; forcing them into a total order would add information not present in the observations.

## Critical limitation

The simulator uses hidden continuous time to schedule events and deliveries. Therefore this is not a derivation of time from nothing. It demonstrates that causal order can be reconstructed from communication relations without exposing timestamps to the observer. The communication network and its event dependencies are the relational substrate.

The directed ring is also a chosen architecture, not a spontaneously discovered topology. The test does not yet include memory-based inference under message loss, delayed observations, or adversarial reordering.

## Conclusion for Ω

A useful distinction emerges:

- **Chronology:** a total ordering, which may require an external convention or clock.
- **Causal order:** a partial ordering derived from relations between events.
- **Relative rate:** requires a comparison structure or repeated interaction; this experiment does not estimate absolute rates.
- **Memory:** may preserve and propagate causal traces, but its role as a generator of temporal structure remains to be isolated.

Ω-028 provides evidence for relational causal order, not for the identity of speed and time.

## Reproduction

```bash
python experiments/omega_asynchronous_causal_order_network_028.py
```
