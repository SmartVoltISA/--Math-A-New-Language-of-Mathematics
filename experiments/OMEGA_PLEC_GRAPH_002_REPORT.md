# Ω × PLEC Graph 002 — Endogenous conflict-boundary pilot

**Date:** 2026-12-24  
**Status:** exploratory pilot; not preregistered before execution  
**Result class:** simulation evidence inside a finite toy model only

## Executive result

The local conflict rule placed the third state `|` into more connected locations than a matched-random control, even though both arms had exactly the same number of births at every time step, the same TTL, the same graph, and the same initial state.

Across 72 factorial cells (3 topologies × 3 sizes × 4 TTLs × 2 update modes), the mean paired difference in time-sampled largest-component fraction was **+0.01368** (1.368 percentage points). The effect was positive in all 72 cells; the cell-wise approximate 95% paired intervals were wholly above zero in 47/72 cells. Pooling the 720 paired seed-cases across the factorial design gives a design-average difference of **+0.01368** with an approximate 95% interval **[+0.01195, +0.01540]**. Final-step largest-component difference averaged **+0.01074**, positive in 65/72 cells, with 26/72 cell-wise intervals wholly above zero; its pooled interval was **[+0.00890, +0.01259]**.

The effect increased strongly with TTL. Average time-sampled LCC paired differences by TTL were:

| TTL | Mean paired Δ LCC |
|---:|---:|
| 1 | +0.00361 |
| 2 | +0.00660 |
| 4 | +0.01668 |
| 8 | +0.02781 |

The average LCC during the eight-step no-birth phase was +0.00306 versus matched random, with pooled approximate 95% interval **[+0.00240, +0.00372]**, positive differences in 48/72 cells and 21/72 cell-wise intervals wholly above zero. This indicates some short-term persistence after birth stops, strongest at TTL 8; it does **not** establish indefinite stability or autonomous self-organization.

## Experimental design

- Graph topologies: Erdős–Rényi-like random graph, Watts–Strogatz small-world graph, and four-module graph with sparse inter-module bridges.
- Sizes: N = 64, 128, 256.
- Mean degree targeted near 6; a 100-seed graph-generation check at N=128 gave means 5.973 (ER), 6.000 (small-world), 5.957 (modular).
- TTL: 1, 2, 4, 8.
- Update mode: synchronous snapshot update or asynchronous shuffled sequential update.
- Replicates: 10 paired seeds per factorial cell.
- Dynamic phase: 24 steps; then 8 steps with all new births disabled.
- Initial state: every node independently assigned +1 or −1 with equal probability; no node starts in state `|`.
- Endogenous birth rule: a non-`|` node is eligible only when its non-`|` neighborhood contains both +1 and −1 and normalized absolute sign imbalance `abs(plus−minus)/(plus+minus)` is at most 0.25. Eligible nodes become `|` with probability 0.35.
- Matched-random control: on the same graph and initial state, random locations are selected with exactly the same number of births at every step as the endogenous arm; TTL is identical.
- Total: 72 cells, 720 paired seed cases, 1,440 arm-runs, 1,440 raw CSV rows.

## Metrics

- `mean_lcc`: mean largest connected component of `|` nodes, sampled every fourth dynamic step (including the final step), normalized by N.
- `final_lcc`: largest-component fraction at the final dynamic step.
- `freeze_mean_lcc`: average largest-component fraction over the eight steps after new births are disabled.
- `post_freeze_lcc`: largest-component fraction after all eight freeze steps.
- `mean_occupancy` and `births`: matching checks, not outcomes expected to differ under this control.

## Integrity checks

- All 1,440 rows were produced by the runner.
- Endogenous and matched-random arms have exactly equal total births for every paired case.
- Mean occupancy is exactly equal for every paired case.
- Graph degree distributions were checked after correcting the modular generator; the earlier denser modular draft was discarded.
- Synchronous updates read a snapshot of the pre-step state; asynchronous updates shuffle node order and expose earlier within-step changes to later nodes.
- Confidence intervals are approximate normal 95% paired intervals, based on only 10 seeds per cell. Cell-wise intervals are unadjusted for 72 comparisons; pooled intervals describe the average across this mixed factorial design, not a universal treatment effect. Treat all intervals as exploratory, not confirmatory.

## Interpretation

The pilot supports a narrow statement: **given this hand-specified local conflict rule, selecting birth locations at conflict-balanced neighborhoods can create more connected `|` clusters than random placement at identical birth counts and lifetimes.** The size of the difference depends strongly on TTL and graph topology.

This is not evidence that a boundary operator arises without a rule. The rule itself is explicitly programmed. It is also not evidence for a new algebra, a physical law, or a general principle of nature. The graph is fixed throughout; this experiment measures spatial clustering of state labels, not creation of durable new edges.

## Limitations and next tests

1. Ten replicates per cell are insufficient for strong confirmatory claims; expand to at least 50–100 seeds after freezing the protocol.
2. Repeat across several independently generated graphs per seed to separate graph-instance effects from initial-state effects.
3. Test threshold sensitivity (0.10, 0.25, 0.40) and birth probability sensitivity (0.15, 0.35, 0.60) without selecting only favorable settings.
4. Add an edge-rewiring arm in which `|` nodes can alter or create links; current experiment cannot test whether a state builds new relationships.
5. Compare against a second control preserving both birth counts and degree-conditioned placement, to distinguish conflict selection from merely choosing high-degree nodes.
6. Analyze cluster-size distributions and time-to-extinction, not only the largest component.

## Reproduction

Requires Python 3, NumPy, and NetworkX.

```bash
python experiments/omega_plec_graph_002.py \
  --csv experiments/omega_plec_graph_002_raw.csv \
  --summary experiments/omega_plec_graph_002_summary.json \
  --seeds 10
```

The protocol is recorded after the pilot execution and is therefore **not a preregistration**. Future confirmatory runs should freeze a dated protocol and code hash before generating outcomes.
