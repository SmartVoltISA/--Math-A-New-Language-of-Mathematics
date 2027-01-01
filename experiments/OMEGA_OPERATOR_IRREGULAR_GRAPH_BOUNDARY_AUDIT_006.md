# Ω-Operator Irregular-Graph Boundary Audit 006

**Date:** 2027-01-01  
**Status:** executed exploratory synthetic audit  
**Graph:** connected Barabási–Albert preferential-attachment graphs  
**Data:** synthetic only; no empirical physical data.

## 1. Question

Does boundary-conditioned diffusion retain its finite-time effect on an irregular graph with heterogeneous node degree, when compared not only with unrestricted diffusion but also with a null control matched by endpoint-degree-pair class?

This is the next falsification step after Audit 005. The purpose is to test whether the earlier result depended on the symmetry and uniform degree of periodic grids.

## 2. Graph construction

For each of 30 seeds, construct a connected undirected preferential-attachment graph:
- 80 vertices;
- start from a 3-vertex clique;
- each subsequent vertex attaches to 2 distinct existing vertices, sampled proportionally to current degree;
- resulting graph has 157 edges;
- degree sequence is heterogeneous and graph is connected.

The graph is fixed during each run. A new graph is generated per seed. Initial node states are sampled independently from N(0, 0.15²).

The diffusion step is:
[
f_{ij}=w_{ij}(x_j-x_i),qquad
x(t+1)=x(t)+rac{0.08}{k_{max}}operatorname{div}(f),
]
where (k_{max}) is the maximum node degree of that seed's graph. There is no reaction term or external forcing. The boundary is the set of edges whose endpoint states have opposite signs.

## 3. Arms

At every step, boundary edges are detected from the current state.

1. **Aligned:** apply conductance (w_b) to the current sign-boundary edges.
2. **Degree-pair-matched null:** within each exact unordered endpoint-degree pair class (degree(u), degree(v)), randomly select the same number of edges as the currently detected boundary edges in that class, then apply (w_b). This preserves the selected edge count in every endpoint-degree-pair class at each step, but not the exact identities or temporal continuity of selected edges.
3. **None:** all conductances remain 1.

The main setting is (w_b=0.12). A sensitivity check uses (w_b=0.5) and (w_b=1.0). Each arm uses the same graph and initial state for a given seed. Runs last 300 steps.

## 4. Executed results

Mean final sign-boundary fraction at step 300, 30 seeds:

| Conductance | Aligned | Degree-pair-matched null | No boundary |
|---|---:|---:|---:|
| 0.12 | 0.4673 | 0.2881 | 0.2025 |
| 0.50 | 0.2851 | 0.2401 | 0.2025 |
| 1.00 | 0.2025 | 0.2025 | 0.2025 |

Across seeds, standard deviations at (w_b=0.12) were:
- aligned: 0.0489;
- degree-pair-matched null: 0.0758;
- no boundary: 0.1013.

Paired seed-level contrasts at (w_b=0.12):
- aligned minus degree-pair-matched null: mean difference 0.17919; bootstrap 95% CI [0.15690, 0.20106]; Monte Carlo sign-flip p ≈ 0.00002.
- aligned minus no-boundary: mean difference 0.26476; bootstrap 95% CI [0.23227, 0.29745]; Monte Carlo sign-flip p ≈ 0.00002.

The bootstrap used 20,000 resamples. The sign-flip test used 50,000 random sign assignments with the +1 correction. These p-values are Monte Carlo estimates, not exact enumerations.

## 5. Interpretation

The aligned boundary-conditioned rule retains a larger sign-boundary fraction than both controls on the tested irregular graphs. The degree-pair-matched null is more demanding than a simple same-count shuffle: it controls the number of damped edges within each endpoint-degree-pair class at each step. The remaining difference therefore cannot be explained solely by the aggregate degree-pair composition of the selected edges.

The conductance sweep behaves as expected for this mechanism:
- at (w_b=0.12), the aligned rule has the strongest retention;
- at (w_b=0.5), the difference is smaller;
- at (w_b=1), all arms coincide because no edge is actually damped.

## 6. Limits and cautions

This is an exploratory result, not a preregistered confirmatory test.
- Only one irregular graph family was tested.
- Graph size and attachment parameter are fixed.
- The null matches edge counts within exact endpoint-degree-pair classes, but not vertex identity, local neighbourhood overlap, community position, or temporal persistence.
- The graph topology is fixed; this audit does not test rewiring.
- The sign cut is derived from the state, while its conductance suppression is explicitly imposed by the update rule.
- A finite-time boundary fraction is not evidence of permanent persistence or autonomous boundary creation.
- The result does not establish a physical law or universal Ω principle.

## 7. Decision

**Supported in this tested synthetic setup:** boundary-aligned conductance reduction delays finite-time sign-boundary loss on the sampled heterogeneous-degree graphs, beyond a null that matches edge counts by endpoint-degree-pair class.

**Not yet supported:** universality across irregular graph families, spontaneous boundary creation, or a claim that boundary dynamics autonomously rewire the relation graph.

## 8. Next falsification gates

1. Repeat on configuration-model and spatially embedded irregular graphs.
2. Add nulls preserving local neighbourhood overlap and community position, not only endpoint degrees.
3. Test multiple initial-state distributions and boundary definitions.
4. Separate conductance adaptation from actual edge addition/deletion/rewiring.
5. Preregister the graph families, seed count, primary endpoint and stopping rule before a confirmatory run.
