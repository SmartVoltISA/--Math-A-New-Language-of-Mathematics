# Ω-Math — Structural Class Discovery Audit 004

**Date:** 2026-12-19  
**Status:** PASS — structural partition discovery with explicit ambiguity accounting  
**Scope:** finite graph structures; not physical ontology or autonomous semantic understanding.

## Question

Can a system discover recurring structural classes without being given entity/relation labels?

## Method

Two established graph procedures are used:

1. **Color refinement (1-WL style):** initialize each vertex by degree, then repeatedly refine its color using its current color and the multiset of neighbor colors. Stop when the partition stabilizes.
2. **Bipartite partitioning:** test whether vertices can be separated into two classes such that every edge joins opposite classes.

Color refinement discovers structural equivalence classes. Bipartite partitioning discovers two incidence sides in each connected bipartite component. Neither procedure, by itself, assigns the semantic names “entity” and “relation”.

## Test cases

### A. Irregular incidence pattern

Five vertices, edges:
`(0,2), (1,2), (1,3), (3,4)`.

Observed:
- 3 stable color-refinement classes after 2 rounds;
- a bipartition of sizes 3 and 2;
- one connected component;
- exactly two semantic orientations remain possible without an anchor.

The graph reveals a nontrivial organization. It does not tell us which side should be called “entity” and which “relation”.

### B. Symmetric four-cycle

Four vertices, edges:
`(0,2), (0,3), (1,2), (1,3)`.

Observed:
- color refinement leaves all four vertices in one color class;
- bipartition sizes are 2 and 2;
- two semantic orientations remain possible.

This is the symmetry limitation from Audit 003, now included as a control.

### C. Non-bipartite control

A triangle is supplied. The bipartition test rejects it. This prevents the procedure from forcing every arbitrary graph into a two-role incidence interpretation.

## Executed results

| Case | Stable color classes | Bipartite | Partition sizes | Semantic orientations |
|---|---:|---|---:|---:|
| Irregular incidence | 3 | yes | 3 / 2 | 2 |
| Four-cycle | 1 | yes | 2 / 2 | 2 |
| Triangle control | 1 | no | — | — |

All four programmed assertions passed in a local execution of the runner.

## Interpretation

1. **Structural differentiation is possible without semantic labels.** Degree and neighborhood patterns can split elements into stable structural classes.
2. **Incidence sides can be recovered in a connected bipartite graph.** The partition is unique up to swapping its two sides.
3. **Semantic naming is not recovered automatically.** “Entity” versus “relation” remains a two-way ambiguity until an anchor or additional rule is supplied.
4. **Symmetry limits local refinement.** The four-cycle remains a single color class under this 1-WL-style refinement.
5. **The method can reject incompatible structures.** The triangle control is not bipartite and is not silently forced into two roles.

## Decision

A candidate Ω mechanism may safely do the following:

`observation → structural signatures → stable classes → incidence partition → ambiguity check → optional anchored role assignment`

It must not do:

`structural class → asserted semantic identity`

unless a declared rule or trusted anchor justifies that final mapping.

This supports a **structural role-discovery layer**, not a proof that semantic roles emerge from binary values alone. The shared binary carrier remains viable, while semantic interpretation remains conditional on structure and anchors.

## Limitations

- 1-WL color refinement is not a complete graph-isomorphism or role-identification procedure; some non-isomorphic structures remain indistinguishable by it.
- The tests are small, deliberately constructed finite examples.
- The bipartite partition is a mathematical partition, not an ontological discovery.
- No canonical Ω-Math v0.9 definitions are changed.

## Reproduction

```bash
python experiments/structural_class_discovery_audit_004.py
```
