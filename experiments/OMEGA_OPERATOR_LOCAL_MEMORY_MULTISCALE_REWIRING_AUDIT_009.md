# Ω-Operator Local Memory and Multiscale Rewiring Audit 009

**Date:** 2027-01-01  
**Status:** exploratory computational audit  
**Data:** synthetic graph simulations only.

## 1. Question

Does adding local memory and multiscale neighbourhood information change the outcome of degree-preserving topology adaptation? Does local adaptation preserve state diversity better than a frozen topology under diffusion?

This audit compares three information scopes:
- current local state only;
- current state plus an exponentially smoothed local-neighbour memory;
- multiscale state: own value, one-hop neighbour mean, two-hop neighbourhood mean, and local memory.

## 2. Graph and dynamics

For each of 20 seeds, generate a connected preferential-attachment graph with:
- 60 vertices;
- initial 3-vertex clique;
- 2 attachments per new vertex;
- 117 undirected edges.

Initial states are sampled independently from N(0, 0.15²). Graph diffusion runs for 180 steps. The graph topology is updated at most once per step.

For a candidate pair of existing edges (u,v) and (a,b), the algorithm tests two degree-preserving cross-swaps. A swap is accepted only if:
1. all four endpoints are distinct;
2. the new edges do not already exist;
3. the graph remains connected;
4. the sum of squared distances between feature vectors of the new edge endpoints is strictly lower than for the old edges.

The feature vectors are standardized across nodes at each step:
- **Current:** own state xᵢ.
- **Memory:** own state xᵢ and memory mᵢ.
- **Multiscale:** own state, one-hop mean, two-hop mean, and memory.

Memory update:
[
m_i(t+1)=0.9m_i(t)+0.1overline{x}_{N(i)}(t+1).
]

Diffusion uses the updated graph and a stable step coefficient (0.08/k_{max,0}), where (k_{max,0}) is the maximum degree of the initial graph. No reaction or external forcing is present.

A frozen-topology arm uses the same initial graphs, states, and diffusion but performs no rewiring.

## 3. Results

Mean final metrics over 20 seeds:

| Mode | Final boundary-edge fraction | State variance | Sign entropy | Successful rewirings |
|---|---:|---:|---:|---:|
| Current local state | 0.10470 | 0.005569 | 0.96749 | 101.30 |
| Local memory | 0.10769 | 0.005469 | 0.97341 | 89.85 |
| Multiscale | 0.12393 | 0.004504 | 0.96868 | 85.00 |
| Frozen topology | 0.26880 | 0.001566 | 0.90062 | 0.00 |

All generated graphs remained connected, and all accepted swaps preserved every node's degree and the total edge count.

## 4. Paired comparisons against frozen topology

Paired seed-level differences in final boundary fraction (adaptive minus frozen):

| Mode | Mean difference | Bootstrap 95% CI | Sign-flip p |
|---|---:|---:|---:|
| Current local state | -0.16410 | [-0.19444, -0.13419] | ≈0.00002 |
| Local memory | -0.16111 | [-0.19615, -0.12735] | ≈0.00002 |
| Multiscale | -0.14487 | [-0.17735, -0.11368] | ≈0.00002 |

Bootstrap intervals use 20,000 paired resamples. Sign-flip estimates use 50,000 random assignments and a +1 correction. These are exploratory within-model comparisons.

## 5. Interpretation

All three adaptive modes produce fewer final sign-boundary edges than frozen topology in this synthetic setup. They also retain higher sign entropy and higher state variance at the finite endpoint, consistent with slower homogenization.

The multiscale feature did **not** outperform the current-only feature on the primary endpoint. Memory produced a slightly higher sign entropy than current-only but did not reduce the boundary fraction further. Therefore, this audit does not support a claim that adding memory or more scales improves the mechanism. It establishes that these feature variants are implementable and produce distinguishable outcomes.

## 6. Important control limitation

A preliminary random-proposal variant was not used as a primary control: the tested implementation still accepted proposals only when the same feature-distance objective improved. It was therefore not a clean random-rewiring null. The primary comparisons in this report are limited to the three adaptive feature scopes versus frozen topology.

A future control must randomize accepted swaps while matching the per-seed accepted-swap count, preserve degree sequence and connectivity, and avoid using the feature objective for acceptance.

## 7. What this does not establish

- No universal self-organization law.
- No proof that memory is necessary or beneficial.
- No evidence that multiscale information improves performance.
- No claim of an optimal hierarchy or scale count.
- No test of dynamic edge weights, signed relations, or non-scalar states.
- No empirical physical data.

## 8. Next falsification gates

1. Implement a genuinely random degree-preserving rewiring control matched to each adaptive run's accepted-swap count.
2. Compare memory time constants (e.g. 0.5, 0.9, 0.99) without changing other settings.
3. Ablate one-hop and two-hop features independently.
4. Measure global graph properties (algebraic connectivity, clustering, modularity) and local properties together.
5. Test whether local adaptation can preserve meaningful heterogeneity without merely delaying diffusion-driven homogenization.
6. Preregister the next confirmatory experiment.

**Conclusion:** local memory and multiscale feature variants were tested. Adaptive rewiring in all three variants reduced finite-time sign-boundary fraction and retained more state diversity than frozen topology in the tested synthetic graphs. However, multiscale information did not outperform current-only information, and a clean random-rewiring matched control remains necessary.
