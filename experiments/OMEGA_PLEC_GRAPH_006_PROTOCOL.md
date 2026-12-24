# OMEGA × PLEC Graph 006 — Protocol Record

Date: 2026-12-24  
Status: Exploratory protocol record. Design fixed before execution; not independently preregistered.

## Question and hypothesis
Does topology-aligned adaptive edge memory provide a functional advantage over a shuffled memory map with the same edge-weight distribution and the same total number of adaptive edge updates?

Primary hypothesis: during a second probe after state washout, LOCAL_ADAPTIVE produces a higher time-averaged largest connected component (LCC) fraction than SHUFFLED_ADAPTIVE.

Null: the mean paired phase-2 LCC difference is zero or negative; alignment of memory with the interactions that created it provides no measurable benefit beyond the same memory distribution and update budget.

## Primary endpoint
phase2_mean_lcc(LOCAL_ADAPTIVE) − phase2_mean_lcc(SHUFFLED_ADAPTIVE), averaged over 40 probe steps after a 15-step no-birth washout and fresh random ±1 state reset.

## Arms
1. STATIC: neutral edge weights; no memory.
2. LOCAL_FIXED: locally trained edge memory retained without decay or adaptation.
3. SHUFFLED_FIXED: exact multiset of trained edge weights randomly permuted over graph edges.
4. LOCAL_DECAY: local training memory decays by 0.98 per step.
5. SHUFFLED_DECAY: shuffled memory decays by the same factor.
6. LOCAL_ADAPTIVE: local memory decays by 0.98 per step and is reinforced on edges incident to newly born | nodes.
7. SHUFFLED_ADAPTIVE: starts with the same shuffled weight distribution as arm 6; each probe step receives exactly the same number of edge updates as its paired LOCAL_ADAPTIVE run, but updates uniformly sampled random edges.

## Design
- Topologies: Erdős–Rényi (ER), Watts–Strogatz small-world (SW), and four-block stochastic modular graph (MOD).
- Sizes: 64 and 128 nodes.
- 40 seeds per topology-size cell; 240 base graphs; seven arms; 1,680 arm-runs.
- Training: 40 steps; probe 1: 40 steps; washout: 15 no-birth steps; probe 2: 40 steps.
- TTL: 3; base birth probability: 0.28; edge reinforcement: 0.20; decay: 0.98; feedback coefficient: 0.9.

## Matching and controls
- All arms on a paired base graph receive the same training birth schedule.
- Training edge-update counts are identical across arms.
- Fixed and decaying shuffled arms preserve the exact trained edge-weight multiset.
- SHUFFLED_ADAPTIVE receives the same per-step number of updates as LOCAL_ADAPTIVE, but places them on random edges.
- State-transition randomness and random edge-placement randomness use independent pseudorandom streams.
- Paired LOCAL/SHUFFLED arms share the state-stream seed.
- Adaptive per-step update counts and final total memory mass are checked exactly/within floating-point tolerance.
- Mean degree is calibrated around six for each topology and size.
- No hidden community labels are used by the update rule.

## Secondary endpoints
Phase-2 final LCC, phase-2 birth count, phase-2 mean | occupancy, phase-1 mean LCC, and final edge-memory excess.

## Interpretation rules
- If the primary paired 95% interval includes zero, do not claim a general local-alignment advantage.
- A positive final-step result does not replace the primary time-averaged endpoint.
- Topology-size subgroup results are exploratory and require independent replication.
- Even a positive result supports only this finite toy model; it does not establish a universal law, physical mechanism, spontaneous emergence, or autonomous self-maintenance.

## Reproduction
```bash
python experiments/omega_plec_graph_006.py --csv omega_plec_graph_006_raw.csv --summary omega_plec_graph_006_summary.json
```
