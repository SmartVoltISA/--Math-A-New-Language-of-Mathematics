# Ω-Math — Binary Relation Encoding Audit 001

**Date:** 2026-12-19  
**Status:** PASS — exhaustive finite encoding-equivalence audit  
**Scope:** representation equivalence only; not a test of physical ontology or universal Ω.

## Question

Can the signed relation domain `RelationState = {−1,+1}` be replaced by an ordinary binary domain without losing the information currently represented by relation polarity?

## Canonical starting point

The current Ω-Math v0.9 language keeps two disjoint typed domains:

- `EntityState = {0,1}`
- `RelationState = {−1,+1}`

Relation absence is a domain condition, not a third relation value. The value `0` also has a separate Ω-0 boundary/reference interpretation; that interpretation is not a relation value and must not be confused with absence.

## Candidate binary encoding

Use a typed relation bit:

- `q = 0` means positive relation (`+1`);
- `q = 1` means negative relation (`−1`);
- absence means the edge is not in the relation domain.

The maps are:

```
q = (1 - r) / 2
r = 1 - 2q
```

For a path, the existing signed product summary is reproduced by parity:

```
SIGN(P) = product(r_i) = (-1)^(q_1 XOR q_2 XOR ... XOR q_n)
```

The bit is still typed as a relation state. It is not interchangeable with an entity-state bit merely because both use the symbols 0 and 1.

## Exhaustive test

The runner enumerates all directed non-self edge slots on three vertices. Each of the six slots has three possibilities: absent, negative, or positive.

- 729 signed configurations were enumerated.
- Every configuration was encoded and decoded.
- Every compatible walk of lengths 1 through 4 was checked for equality of signed-product and binary-parity summaries.
- A presence-only projection was also evaluated.

## Results

| Check | Result |
|---|---:|
| Signed configurations including absence | 729 |
| Typed-binary round-trip checks | 729 / 729 |
| Compatible path-summary checks | 21,924 / 21,924 |
| Distinct presence-only topologies | 64 |
| Maximum signed configurations collapsed into one presence topology | 64 |

**PASS:** the typed binary encoding is bijective on the declared finite domain and preserves the tested path sign summary.

**LOSS:** presence-only adjacency is not equivalent. It discards polarity: a complete six-edge topology alone can correspond to 64 distinct signed configurations.

## Decision

1. The literal symbols `+1` and `−1` are **not mathematically indispensable** for this representation. Their information can be recoded as a typed binary bit.
2. The distinction between the two relation states **is indispensable** if the current Ω-Math semantics and sign-sensitive path summary are to be preserved.
3. A plain untyped binary alphabet is not an adequate specification by itself. Entity bits and relation bits remain different types with different meanings.
4. Relation absence must remain separate from both binary relation values.
5. The Ω-0 boundary/reference concept must remain separate from relation absence and from the relation bit value `0`.
6. This result establishes an encoding equivalence for the tested formal operations. It does not establish that nature is fundamentally binary, nor that Ω is a universal physical theory.

## Recommendation

Do not change the canonical Ω-Math v0.9 primitive domains yet. Retain the signed form as the canonical semantic notation and register the typed-binary form as an equivalent encoding candidate. A later language version may choose binary surface notation if the full operator/runtime conformance suite is updated and passes.

## Reproduction

From the repository root:

```bash
python experiments/binary_relation_encoding_audit_001.py
```

The runner uses only the Python standard library and prints the complete machine-readable result as JSON.
