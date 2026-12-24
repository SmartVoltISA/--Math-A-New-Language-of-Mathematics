# Ω × PLEC Graph 003 — preregistration
Date: 2026-12-24
Status: protocol recorded before execution.

## Question
Does a temporary boundary state | produce structural effects when it locally changes network edges, beyond static-network and equal-count random-rewiring controls?

## Hypothesis and null
H1: local triadic closure initiated by | increases time-integrated and post-birth largest-component fraction relative to matched random rewiring.
H0: local rewiring has no advantage over matched random rewiring.

## Fixed design
- N={64,128}; topologies ER, Watts–Strogatz-like ring lattice, and four-community modular graph.
- 60 paired seeds per size/topology cell; 3 arms (LOCAL, RANDOM, STATIC); 1,080 arm-runs.
- Mean degree target ≈6. Modular within probability is recalculated as p_in=(6-(N-N/4)*0.04)/(N/4-1), with p_out=0.04.
- 90 synchronous ticks: 60 birth-enabled, then 30 no-birth observation ticks.
- Initial node states ±1 equiprobable; TTL(|)=4.
- Birth criterion: both signs among nonzero neighbors and normalized imbalance <=0.34; probability 0.35 in LOCAL.
- LOCAL: each active | node attempts local triadic closure, adding a link between two nonadjacent neighbors and removing one existing edge to conserve edge count.
- RANDOM: exactly the same successful edge-edit count per tick as LOCAL, but added nonedges are sampled uniformly.
- STATIC: no edge edits.
- RANDOM and STATIC use the exact per-tick | birth counts produced by LOCAL; birth sites are sampled uniformly among nonzero nodes.
- Each triplet shares initial graph and node states; deterministic independent random streams.

## Primary outcomes
Mean largest | component fraction during birth phase; mean largest | component fraction during observation phase.
Secondary: final observation LCC, mean | occupancy, successful edge edits, fraction of initial edges retained.

## Analysis
Paired LOCAL−RANDOM and LOCAL−STATIC differences, overall and by N/topology; 95% normal-approximation paired intervals. No outcome-based exclusions.

## Interpretation limits
Finite toy simulation only. Birth criterion and rewiring rule are designed mechanisms, not a derived physical law.