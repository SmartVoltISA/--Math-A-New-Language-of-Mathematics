# Ω × PLEC Graph 002 — Protocol record

**Protocol status:** recorded after exploratory pilot; not preregistered.  
**Purpose:** distinguish endogenous conflict-based placement of the third state from random placement when birth counts and lifetimes are held fixed.

## Hypothesis
H1: A node-local rule that activates `|` at neighborhoods containing balanced opposing signs produces a larger connected component of `|` nodes than random placement under the same per-step birth schedule and TTL.

## Null hypothesis
H0: Conditional on exact per-step births, graph, initial state, update mode, and TTL, conflict-based placement does not increase the largest connected component relative to random placement.

## Primary metric
Paired difference in time-sampled largest-component fraction (`mean_lcc`), averaged across seeds within each factorial cell.

## Factors
Topologies ER-like / small-world / modular; N 64/128/256; TTL 1/2/4/8; synchronous/asynchronous update; 10 paired seeds per cell for this exploratory pilot.

## Birth mechanism
Initial nodes are ±1 only. A nonzero node is eligible when its nonzero neighborhood contains both signs and `abs(plus−minus)/(plus+minus) <= 0.25`; it activates as `|` with probability 0.35. `|` expires after TTL updates and returns to the local majority sign, with a random ±1 tie-break.

## Control
Same graph, initial state, TTL, and exact per-step birth counts; choose birth locations uniformly from currently non-`|` nodes. This isolates placement from birth quantity and lifetime.

## Execution
24 dynamic steps, then 8 no-birth steps. Paired seed design. Approximate normal 95% paired intervals per cell. No optional stopping; all specified cells included.

## Scope boundary
Fixed graph only; no edge creation or rewiring. This tests state placement and clustering, not graph growth, physical emergence, or a universal Ω law.
