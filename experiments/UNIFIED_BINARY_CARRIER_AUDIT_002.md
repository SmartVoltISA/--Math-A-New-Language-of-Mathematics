# Ω-Math — Unified Binary Carrier Audit 002

**Date:** 2026-12-19  
**Status:** PASS — exhaustive finite representation audit  
**Scope:** shared binary carrier with explicit semantic role; not physical validation.

## Question

Can entity states and relation states use one common binary carrier `B={0,1}`, rather than maintaining different numeric alphabets, while preserving their distinct meanings?

## Candidate representation

Use one carrier:

```
B = {0,1}
```

Interpret values by their declared role:

- `EntityBit`: 0 and 1 are the two entity states.
- `RelationBit`: 0 encodes positive relation (+1); 1 encodes negative relation (−1).
- Relation absence is not a bit. It is represented by the edge not belonging to the relation domain.

Encoding:

```
entity_bit = entity_state
relation_bit = (1 - relation_sign) / 2
relation_sign = 1 - 2 * relation_bit
```

The carrier is shared, but semantic roles remain explicit through the field/type context. This is a single alphabet, not an untyped single semantic type.

For a path, the existing product of signs is preserved by bit parity:

```
product(relation_signs) = (-1) ** XOR(relation_bits)
```

## Exhaustive finite test

The test enumerates:

- all 8 assignments of entity states over three nodes;
- all 729 relation assignments over six directed non-self edge slots, with each slot absent, negative or positive;
- all combined entity/relation configurations;
- all compatible walks of lengths 1 through 4.

It checks entity round trips, pairwise entity distinction, relation round trips, and preservation of path sign summaries.

## Results

| Check | Result |
|---|---:|
| Combined configurations | 5,832 |
| Entity round-trip checks | 24 / 24 |
| Pairwise entity-distinction checks | 24 / 24 |
| Relation round-trip checks | 34,992 / 34,992 |
| Compatible path-semantics checks | 175,392 / 175,392 |
| Distinct presence topologies | 64 |

**PASS:** the common binary carrier preserves the tested entity and relation semantics when the role/type is retained.

## Critical counterexample: why untyped binary is insufficient

The same raw bit has different meanings in different roles:

| Raw bit | Entity role | Relation role |
|---|---|---|
| 0 | entity state 0 | positive relation (+1) |
| 1 | entity state 1 | negative relation (−1) |

If role/type information is removed, the raw bit alone cannot tell which semantic object it represents. The representation becomes ambiguous.

Thus:
- one binary alphabet is sufficient;
- one untyped semantic type is not sufficient for the current model;
- relation absence remains separate from both bit values;
- the Ω-0 boundary/reference concept remains separate from relation absence and relation state.

## Decision

The experiment supports a **shared binary carrier with role-typed interpretation** as an equivalent encoding of the tested Ω-Math primitives and path-sign summary.

It does **not** prove that entities and relations are ontologically the same kind of thing, that nature is fundamentally binary, or that Ω is a universal physical theory.

Do not replace the canonical v0.9 specification yet. Register this as an equivalent encoding candidate. A future version may adopt the common binary surface notation only after full parser, runtime, operator and cross-repository conformance.

## Reproduction

```bash
python experiments/unified_binary_carrier_audit_002.py
```

The runner uses only the Python standard library and prints the full result as JSON.
