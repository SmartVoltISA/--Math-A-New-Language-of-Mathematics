# Ω-Math — Binary Foundation Equivalence Audit 003

**Status:** PASS for the declared finite representation-equivalence scope.  
**Date:** 2026-12-20  
**Canonical impact:** none; Ω-Math v0.9 is unchanged.

## Question

Can the signed relation notation `{-1,+1}` be removed from the formal representation and replaced by one binary carrier `B={0,1}`, while preserving the tested Ω-Math structure?

## Candidate representation

Use a shared carrier:
```
B = {0,1}
EntityBit ∈ B
RelationBit ∈ B
```

Relation encoding:
```
RelationBit 0 ↔ legacy relation sign +1
RelationBit 1 ↔ legacy relation sign -1
bit = (1 - sign) / 2
sign = 1 - 2 * bit
```

The type role remains explicit: `EntityBit` and `RelationBit` are not interchangeable semantic types. The same raw bit has a role-dependent interpretation.

Relation absence is not encoded by either bit. It remains absence from the relation domain `D_R`.

For a non-empty path:
```
legacy product(signs) = (-1) ** XOR(relation_bits)
```
The path remains an ordered sequence of relations; the parity expression is only its derived polarity summary.

## Test design

The standard-library runner exhaustively enumerates:
- 3 entities;
- 8 entity-state assignments;
- 6 directed non-self edge slots;
- 3 states per edge slot: absent, legacy negative, legacy positive;
- 729 relation assignments;
- 5,832 combined entity/relation configurations;
- compatible directed walks up to length 4.

It checks entity-state preservation, entity distinction, relation-domain preservation, relation round trips, incidence, cycle predicates, ordered path structure, compatible concatenation, and path sign summaries. It also checks that absence is rejected as a relation value.

## Results

| Check | Count |
|---|---:|
| Combined configurations | 5,832 |
| Entity-state round trips | 17,496 |
| Entity distinction comparisons | 17,496 |
| Relation-domain slot checks | 34,992 |
| Relation value round trips | 23,328 |
| Absence-not-a-value checks | 5,832 |
| Incidence checks | 526,176 |
| Ordered path structure checks | 175,392 |
| Cycle predicate checks | 175,392 |
| Path sign summary checks | 175,392 |
| Compatible concatenation checks | 2,864,448 |

**Result: PASS** for the tested finite semantics. No mismatch was found.

## What this establishes

1. The literal signs `+1` and `-1` are not mathematically necessary as the *surface encoding* of relation polarity.
2. Their represented distinction is still necessary for the current sign-sensitive semantics. It is carried by relation bits 0 and 1.
3. Entity and relation fields can share the same binary carrier, provided their semantic roles remain typed.
4. Absence must remain outside the relation-value domain.
5. Path order and endpoint structure remain explicit; a path is not reduced to one bit.
6. The path polarity summary can be calculated by XOR parity instead of signed multiplication.

## What this does not establish

- It is not a proof that all of Ω-Math v0.9, every runtime operator, every parser path, or every external bridge has been ported.
- It does not prove that nature is fundamentally binary.
- It does not make entity and relation roles identical.
- It does not eliminate distinctions; it changes their encoding.

## Binary textual notation candidate

A future syntax could remove signed relation literals entirely:

```
entity A 0
entity B 1
relation A B 0 rAB
relation B C 1 rBC
path P = A -> B -> C
concat Q P R
```

Here `0` and `1` in relation declarations are typed relation bits. The word `concat` replaces the overloaded plus glyph for path concatenation. No `+` or `-` sign is needed in the candidate relation syntax.

This is a proposal only. Existing v1.0 parser syntax still accepts signed relation literals and has not been replaced by this candidate.

## Decision

**Adopt the shared binary carrier as an equivalent representation candidate, not yet as the canonical language.**

Next gate before promotion:
- implement a binary parser/IR adapter;
- run the complete existing runtime and conformance suite against both encodings;
- compare outputs operator-by-operator;
- include malformed inputs, parallel relations, empty paths, nondeterminism, memory, quotient and transformation tests;
- verify cross-repository consumers.

Do not modify Ω-Math v0.9 canonical definitions until that gate passes.

## Reproduction

```bash
python experiments/omega_binary_foundation_equivalence_audit_003.py
```

The runner uses only the Python standard library and prints JSON results.
