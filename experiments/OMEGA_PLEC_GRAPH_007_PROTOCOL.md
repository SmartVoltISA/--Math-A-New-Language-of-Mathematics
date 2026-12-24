# OMEGA × PLEC Graph 007 — Replication Protocol

Date: 2026-12-24  
Status: Primary contrast and analysis plan fixed before the 100-seed execution in this session; not independently preregistered.

## Research question

Does adaptive edge memory aligned with the local interactions that produced it improve later connectedness, compared with a shuffled memory map that preserves the same edge-weight distribution and receives exactly the same per-step number of adaptive edge updates?

## Primary hypothesis

During probe phase 2, after a 15-step no-birth washout and reset of node states, LOCAL_ADAPTIVE has a higher time-averaged largest connected component (LCC) fraction than SHUFFLED_ADAPTIVE.

## Null hypothesis

The paired mean difference in phase-2 time-averaged LCC is zero. Any apparent advantage of local memory placement is compatible with sampling variation.

## Primary endpoint and contrast

`mean_LCC_phase2(LOCAL_ADAPTIVE) - mean_LCC_phase2(SHUFFLED_ADAPTIVE)`

The endpoint is the mean largest connected component fraction over all 40 updates in the second probe phase.

## Arms

1. STATIC — neutral edge weights, no adaptive reinforcement.
2. LOCAL_ADAPTIVE — edge weights are reinforced on edges incident to newly born `|` nodes; weights decay by 0.98 per step.
3. SHUFFLED_ADAPTIVE — starts from the same trained edge-weight multiset randomly permuted over graph edges; each probe step receives exactly the same number of edge updates as the paired LOCAL_ADAPTIVE run, but updates are assigned to random edges.

## Design

- Topologies: Erdős–Rényi (ER), Watts–Strogatz small-world (SW), four-block stochastic modular graph (MOD).
- Sizes: 64 and 128 nodes.
- 100 seeds per topology-size cell; 600 base graphs total.
- Three arms; 1,800 arm-runs.
- Training: 40 steps.
- Probe phase 1: 40 steps.
- Washout: 15 steps without new births; transient `|` states expire.
- Probe phase 2: 40 steps from a fresh random ±1 node-state assignment.
- TTL=3; base birth probability=0.28; reinforcement increment=0.20; decay factor=0.98; feedback coefficient=0.9.
- Target mean degree approximately six.

## Matching

- All arms on a base graph share the same graph, initial node states and training birth schedule.
- Training edge-update budgets are identical.
- LOCAL_ADAPTIVE and SHUFFLED_ADAPTIVE receive exactly equal numbers of edge updates at every probe step, not merely equal totals.
- The shuffled control preserves the trained edge-weight distribution but breaks the mapping between memory values and their original edges.
- The graph substrate remains fixed during each run.

## Statistical analysis

- Paired differences are computed within each topology-size-seed block.
- Primary uncertainty: paired Student-t 95% interval and nonparametric percentile bootstrap 95% interval (20,000 resamples).
- Primary significance check: two-sided paired sign-flip randomization test (100,000 Monte Carlo sign assignments).
- The primary endpoint is the sole confirmatory-style endpoint.
- Final-step LCC, birth count and occupancy are secondary.
- Topology-size subgroup contrasts are exploratory; nominal subgroup p-values are not multiplicity-adjusted and must not be treated as independent confirmatory findings.

## Falsification / interpretation gates

- If the primary interval includes zero, do not claim a pooled local-alignment advantage.
- A positive secondary endpoint cannot replace a negative or inconclusive primary endpoint.
- A pooled positive result with heterogeneous subgroup effects supports only the tested synthetic setup, not a topology-independent law.
- No result here establishes physical memory, spontaneous emergence, or autonomous self-maintenance.

## Reproduction

```bash
python experiments/omega_plec_graph_007.py --csv omega_plec_graph_007_raw.csv --summary omega_plec_graph_007_summary.json
```
