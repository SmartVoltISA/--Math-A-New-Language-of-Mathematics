# Ω-Math — Structural Role Recovery Audit 003

**Date:** 2026-12-19  
**Status:** PASS — finite identifiability counterexample and anchor control  
**Scope:** formal role identifiability in finite representations; not physical ontology.

## Question

Can a system recover whether an element is an entity or a relation from structure alone, without being given semantic type labels?

## Test design

Three information regimes are distinguished:

1. **Explicit type:** the role is supplied. This is a control, not role discovery.
2. **Incidence structure only:** elements and incidence are visible, but the two role classes are not named.
3. **Flat untyped bits:** only a bit payload is visible; field role and incidence schema are removed.

## Structural counterexample: the four-cycle

Consider an unlabeled incidence graph with four vertices and edges:

`(0,2), (0,3), (1,2), (1,3)`

This is the complete bipartite graph `K₂,₂`, also a four-cycle. It admits two complementary bipartitions. Both satisfy the same incidence observations. One partition can be interpreted as entity-elements and the other as relation-elements; swapping the role names changes no observed edge.

Therefore, incidence structure alone does not always determine which class is ontologically “entity” and which is “relation”. The graph determines a bipartition only up to a global role swap.

## Anchor control

If one vertex is independently declared to be an entity, the bipartition is fixed and the remaining roles become uniquely recoverable in this example.

This is important: the system does not create semantic meaning from nothing. It propagates a minimal anchor through structural constraints.

## Flat binary collision

The raw payload `(0,1)` can be interpreted as:
- two entity-state bits; or
- two relation bits, which decode under Audit 002 as signs `(+1,−1)`.

The bit sequence is identical. Without role, position, or schema information, the payload cannot decide between these interpretations.

## Results

The runner checks:
- the number of valid bipartitions of the unlabeled `K₂,₂` incidence graph;
- whether a global role swap preserves the observation;
- whether one known role anchor yields a unique partition;
- whether the same flat bit payload has distinct semantic interpretations.

Run:

```bash
python experiments/structural_role_recovery_audit_003.py
```

## Decision

1. **Structure can reveal roles conditionally.** If the representation contains incidence constraints and enough asymmetry or a trusted anchor, roles may be inferred.
2. **Structure does not guarantee unique semantic role recovery.** The `K₂,₂` counterexample has two equally valid role assignments under the same unlabeled observation.
3. **A flat binary sequence is insufficient.** Values `0` and `1` do not identify whether they encode entity state or relation polarity.
4. **An anchor is information.** A known role, an asymmetric structural rule, or an explicit grammar can resolve ambiguity, but each supplies a constraint not contained in the raw bits alone.
5. **Do not remove semantic roles from Ω-Math v0.9.** A shared binary carrier remains viable, but role interpretation must be carried by structure, schema, or a justified anchor.

## Boundary of the result

This is a proof about identifiability in the tested finite representation. It does not prove that entities and relations are fundamentally distinct or identical in nature. It shows exactly when the chosen encoding does or does not contain enough information to distinguish their roles.
