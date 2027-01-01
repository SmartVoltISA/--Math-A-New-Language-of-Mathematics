# Ω-Operator Local-Similarity Rewiring Audit 008

**Date:** 2027-01-01  
**Status:** exploratory synthetic experiment, executed locally  
**Purpose:** test whether a local information rule can guide topology rewiring without directly instructing the system to connect equal-sign nodes.

## 1. Question

Audit 007 proposed a sign-aligned rewiring rule. That rule is highly prescriptive: it explicitly chooses endpoints from opposite-sign boundary edges and reconnects same-sign endpoints.

Audit 008 replaces that rule with a local similarity objective. The rewiring mechanism is not told to connect positive nodes to positive nodes or negative nodes to negative nodes. Instead, it compares local state descriptions and accepts a degree-preserving edge swap only when the proposed new pairs have lower feature distance.

## 2. Graph and state

For each of 30 seeds, construct a connected Barabási–Albert graph with 80 vertices, initial clique size 3, and 2 attachments per new vertex. Each graph has 157 edges. The graph is regenerated per seed.

Initial node state:
[
x_i(0)simmathcal{N}(0,0.15^2).
]

At each step, compute a two-component local feature:
[
z_i(t)=left(x_i(t),;rac{1}{k_i}sum_{jin N(i)}x_j(t)ight).
]
The first component is the node's current state; the second is its local neighbourhood mean.

## 3. Local rewiring rule

Sample two existing edges ((u,v)) and ((a,b)), with four distinct endpoints. Consider the two degree-preserving cross-swaps:
- ((u,a),(v,b))
- ((u,b),(v,a))

For a candidate swap, calculate the sum of squared feature distances of the two proposed endpoint pairs:
[
J_{mathrm{new}}=|z_p-z_q|^2+|z_r-z_s|^2.
]
Compare it with the current pairing cost:
[
J_{mathrm{old}}=|z_u-z_v|^2+|z_a-z_b|^2.
]

Accept the candidate only if (J_{mathrm{new}}<J_{mathrm{old}}), no duplicate edge is created, and the resulting graph remains connected. The features are recalculated from the current state and current graph at each time step. Each step tries up to 12 sampled edge pairs and accepts at most one swap.

**No sign comparison appears in the rewiring objective.** The sign boundary is measured only as an outcome.

## 4. Controls

Three arms use the same graph and initial state for each seed:

1. **Local similarity:** apply the rule above.
2. **Random matched rewiring:** perform random degree-preserving connected edge swaps, with the target number of successful swaps matched to the number achieved by the local-similarity arm for that seed.
3. **Frozen topology:** do not rewire.

All arms then use the same unweighted graph diffusion:
[
x(t+1)=x(t)+rac{0.08}{k_{max}}operatorname{div}(x_j-x_i).
]
There is no boundary-specific conductance reduction, no reaction term and no external forcing. The simulation runs for 300 steps.

Matching the successful swap count is important: it separates the effect of *which* rewires are selected from the effect of simply performing more rewires.

## 5. Results

Mean final sign-boundary fraction after 300 steps, 30 seeds:

| Arm | Mean boundary fraction | Across-seed SD | Mean successful rewires |
|---|---:|---:|---:|
| Local similarity | 0.08110 | 0.02250 | 176.97 |
| Random matched rewiring | 0.21062 | 0.09103 | 176.97 |
| Frozen topology | 0.23715 | 0.07672 | 0.00 |

All tested graphs remained connected and retained 157 edges. Every accepted swap preserved the degree of each individual vertex.

### Paired contrasts

Paired differences are local-similarity minus control:

| Contrast | Mean difference | Bootstrap 95% CI | Monte Carlo sign-flip p |
|---|---:|---:|---:|
| Local − random matched | −0.12951 | [−0.16157, −0.09639] | ≈0.00002 |
| Local − frozen | −0.15605 | [−0.18301, −0.12675] | ≈0.00002 |

The bootstrap used 20,000 paired resamples. The sign-flip test used 50,000 random sign assignments with the +1 correction. These are Monte Carlo estimates.

## 6. Interpretation

In this synthetic setup, a local similarity objective can guide degree-preserving rewiring toward a graph with a lower final sign-boundary fraction than both a random-rewiring control with the same number of successful swaps and a frozen graph.

This is a stronger result than simply showing that rewiring occurs: the selection rule matters, not merely the number of rewires.

However, it is not yet evidence of universal self-organization. The feature definition and objective explicitly reward edges between nodes with similar local state descriptions. The observed sign-boundary reduction is an indirect consequence of this similarity objective under the chosen diffusion dynamics.

## 7. Limits

- Only one graph family (Barabási–Albert) and one graph size were tested.
- The local feature contains the node state and neighbour mean; alternative feature definitions may behave differently.
- The candidate search is local and stochastic (up to 12 sampled edge pairs per step), not a global optimum.
- Connectivity is enforced as a hard acceptance condition.
- The endpoint metric is sign-boundary fraction; other structural or dynamical outcomes were not tested.
- This is an exploratory, not preregistered confirmatory, experiment.
- No physical data are involved.

## 8. Decision

**Supported in this tested model:** a local state/neighbourhood similarity rule can guide degree-preserving topology rewiring and reduce the final sign-boundary fraction beyond a swap-count-matched random control.

**Not established:** spontaneous structure formation without an objective, universality across graph families, or a physical law.

## 9. Next falsification gates

1. Replace the two-component feature with alternatives (state only, neighbourhood mean only, multi-hop local signature) and compare under the same protocol.
2. Test a feature permutation control to check whether node-feature identity matters.
3. Test configuration-model and spatially embedded graphs.
4. Measure modularity, spectral gap, path lengths, mixing time and robustness alongside sign-boundary fraction.
5. Preregister one confirmatory feature and graph-family protocol.
