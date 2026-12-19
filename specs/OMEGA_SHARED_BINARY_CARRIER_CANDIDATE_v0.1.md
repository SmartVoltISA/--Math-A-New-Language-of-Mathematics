# Ω-Math — Shared Binary Carrier Candidate v0.1

**Status:** EXPERIMENTAL / NOT CANONICAL  
**Basis:** Binary Foundation Equivalence Audit 003  
**Canonical compatibility target:** Ω-Math v0.9

## 1. Proposal

Replace the two numeric surface alphabets with one carrier:

`B = {0,1}`

Retain distinct semantic roles:
- `EntityBit ∈ B`
- `RelationBit ∈ B`

This is one carrier, not one untyped semantic type.

## 2. Relation mapping

`0` in a relation field encodes legacy `+1`.  
`1` in a relation field encodes legacy `-1`.

```
encode(sign) = (1 - sign) / 2
decode(bit) = 1 - 2 * bit
```

These are representation maps, not arithmetic interpretations of relation bits.

## 3. Absence

A relation is present exactly when its edge belongs to `D_R`. Absence is not a third bit and is not encoded as 0.

## 4. Path polarity

For a non-empty path `P`:

`SIGN(P) = (-1) ** XOR(relation_bits(P))`

This preserves the v0.9 signed-product summary. It does not replace the ordered path object.

## 5. Candidate surface syntax

```
entity A 0
entity B 1
relation A B 0 rAB
relation B C 1 rBC
path P = A -> B -> C
concat Q P R
```

The word `concat` is used instead of `+` to avoid collision with the legacy positive relation sign and to remove sign glyphs from the candidate syntax.

## 6. Non-goals

This proposal does not:
- merge EntityBit and RelationBit semantic types;
- encode absence as a bit;
- collapse a path into a scalar;
- assert that nature is fundamentally binary;
- change the Ω-0 boundary/reference interpretation;
- change canonical Ω-Math v0.9.

## 7. Promotion gate

Promotion requires a binary parser and IR adapter plus full differential conformance against the current runtime, including every canonical operator, parser edge case, external bridge, and cross-repository consumer. The finite audit 003 is necessary evidence, not sufficient evidence for full promotion.

**Decision:** retain as an equivalent-encoding candidate pending full conformance.
