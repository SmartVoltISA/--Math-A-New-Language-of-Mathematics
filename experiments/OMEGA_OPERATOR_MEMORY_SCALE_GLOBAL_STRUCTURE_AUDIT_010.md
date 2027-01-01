# Ω-Operator Audit 010 — Memory, Scale Ablation and Global Structure

**Date:** 2027-01-01  
**Status:** exploratory computational audit; 10 paired seeds per condition  
**Data:** synthetic graphs only. Not preregistered.

## 1. Question

Does local memory or wider neighbourhood information improve topology adaptation, and does a reduction in local sign-boundary edges correspond to better global graph organization?

Audit 010 separates three outcomes:
1. local sign-boundary fraction;
2. diversity of node signs (binary entropy);
3. global graph connectivity quality (algebraic connectivity, λ₂, and λ₂/λmax).

This distinction matters: fewer sign-disagreeing edges do not automatically mean a better-connected or more robust graph.

## 2. Model and protocol

For each seed:
- generate a connected Barabási–Albert graph with 60 vertices and 116 edges;
- initialize node state independently from N(0, 0.15²);
- run 140 synchronous diffusion steps;
- permit at most one accepted degree-preserving edge swap per step;
- reject swaps that disconnect the graph;
- preserve each node's degree exactly.

The local feature channels are:
- **current:** node state and mean state of its immediate neighbours;
- **memory:** current channels plus an exponential moving average of local neighbour state;
- **scale2:** current channels plus mean state in the two-hop neighbourhood;
- **multi:** current, one-hop, two-hop and memory channels.

Each feature channel is standardized across nodes before comparing endpoint feature distances. A candidate edge swap is accepted only if it strictly decreases the sum of squared feature distances across the two new edges.

Memory update:
[
m_i(t+1)=0.95m_i(t)+0.05\,\overline{x}_{N(i)}(t+1).
]

Memory time-constant sensitivity was also run at EMA coefficients corresponding to update rates 1/5, 1/20 and 1/60.

### Controls

- **No rewiring:** topology remains fixed.
- **Random matched topology control:** a connected degree-preserving random double-edge-swap procedure is applied to the initial graph using exactly the same total number of successful swaps as the current-feature adaptive run for that seed. Diffusion is then run for 140 steps on that randomized final topology.

Important limitation: random matched swaps are applied before diffusion, while adaptive swaps are interleaved with diffusion. This matches the total number of successful swaps and preserves the degree sequence, but does not match their temporal schedule. It is therefore a topology-count-matched control, not a fully time-matched causal control.

Ten seeds were used for the principal comparisons and memory-duration sweep. This is exploratory and small-sample.

## 3. Main outcomes

Means over 10 seeds:

| Adaptive feature set | Boundary fraction | Sign entropy | State variance | Mean successful swaps | λ₂ | λ₂/λmax |
|---|---:|---:|---:|---:|---:|---:|
| Current | 0.10345 | 0.97655 | 0.005428 | 92.1 | 0.13789 | 0.00786 |
| Memory (rate 1/20) | 0.11810 | 0.96154 | 0.005337 | 89.9 | 0.16037 | 0.00886 |
| Two-hop scale | 0.11897 | 0.97335 | 0.005083 | 85.0 | 0.15438 | 0.00867 |
| Multiscale + memory | 0.11552 | 0.97897 | 0.005061 | 86.3 | 0.14236 | 0.00796 |
| No rewiring | 0.26293 | 0.88372 | 0.001584 | 0.0 | 0.62740 | 0.03488 |

The adaptive rules reduce the final sign-boundary fraction and preserve higher sign entropy than the fixed-topology condition. However, all adaptive conditions have substantially lower λ₂ and λ₂/λmax than the fixed-topology graph. The graph remains connected, but its global spectral connectivity is weaker.

This is a key trade-off: local boundary reduction is not equivalent to global structural improvement.

## 4. Matched-count random topology control

For the current-feature adaptive rule, the random degree-preserving topology control used the same number of successful edge swaps per seed.

| Condition | Boundary fraction | Mean swaps | λ₂ |
|---|---:|---:|---:|
| Current-feature adaptive | 0.10345 | 92.1 | 0.13789 |
| Random matched-count topology | 0.25862 | 92.1 | 0.47002 |

Paired difference (adaptive minus random matched-count):
- mean: −0.15517;
- bootstrap 95% interval: [−0.19052, −0.11379];
- Monte Carlo paired sign-flip p ≈ 0.00184.

The adaptive rule is associated with a lower sign-boundary fraction than the random topology control. But the spectral connectivity is also lower (λ₂ 0.13789 vs 0.47002). The control's timing differs as described above.

## 5. Memory-duration sensitivity

| EMA update rate | Boundary fraction | Sign entropy | λ₂ |
|---|---:|---:|---:|
| 1/5 | 0.11293 | 0.97559 | 0.14244 |
| 1/20 | 0.11810 | 0.96154 | 0.16037 |
| 1/60 | 0.11983 | 0.97516 | 0.14836 |

No monotonic improvement with longer memory was observed. In this setup, memory duration is not a demonstrated performance lever.

## 6. Interpretation

Three conclusions are supported within this limited synthetic model:

1. Local feature-based rewiring reduces sign-disagreeing edges relative to a fixed topology and a random topology control with the same total number of swaps.
2. Adding memory or two-hop features does not outperform the simple current/local feature set on the primary boundary endpoint.
3. Lower boundary fraction comes with a substantial reduction in algebraic connectivity. The mechanism can create a more segregated topology while weakening global graph integration.

Therefore, the current objective is incomplete if the desired system must preserve both local coherence and global integration.

## 7. What is not established

- No universal benefit of memory or multiscale features.
- No proof of optimal topology or robust global organization.
- No proof of autonomous self-organization in a physical system.
- No fully time-matched random-rewiring control.
- No large-sample confirmatory inference.
- No proof that the chosen sign entropy is a sufficient measure of diversity.

## 8. Decision and next experiment

**Decision:** do not promote “minimize local feature distance” as a complete Ω topology operator. It improves one local metric while degrading a global spectral metric.

Audit 011 should test a constrained multi-objective operator:
[
J = J_{local} + \gamma J_{global} + \eta J_{diversity},
]
with a preregistered sweep over \(\gamma\) and \(\eta\), explicit lower bounds on λ₂ and sign entropy, and a fully time-matched random control. The objective should be to find a Pareto frontier rather than a single scalar winner.

This audit is exploratory; all reported claims are restricted to the declared graph family, update rules and seeds.
