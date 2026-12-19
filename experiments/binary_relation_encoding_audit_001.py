#!/usr/bin/env python3
"""Exhaustive audit: signed relation states vs a typed binary encoding.

This is an encoding-equivalence test, not a test of Ω as a physical ontology.
Relation absence is represented by membership in the relation domain, never by
either binary relation value.
"""
from __future__ import annotations

import itertools
import json


NODES = range(3)
EDGES = tuple((i, j) for i in NODES for j in NODES if i != j)
WALKS = tuple(
    tuple((ns[k], ns[k + 1]) for k in range(length))
    for length in range(1, 5)
    for ns in itertools.product(NODES, repeat=length + 1)
    if all(ns[k] != ns[k + 1] for k in range(length))
)


def encode_relation(sign: int | None) -> int | None:
    """Encode +1 as bit 0 and -1 as bit 1; None means absent from domain."""
    if sign is None:
        return None
    if sign not in (-1, +1):
        raise ValueError("relation sign must be -1, +1, or None")
    return 0 if sign == +1 else 1


def decode_relation(bit: int | None) -> int | None:
    """Inverse of encode_relation; absence remains a domain condition."""
    if bit is None:
        return None
    if bit not in (0, 1):
        raise ValueError("relation bit must be 0, 1, or None")
    return +1 if bit == 0 else -1


def signed_path_summary(path: tuple[tuple[int, int], ...],
                        relations: dict[tuple[int, int], int | None]) -> int:
    result = +1
    for edge in path:
        value = relations[edge]
        if value is None:
            raise ValueError("path contains an absent relation")
        result *= value
    return result


def binary_path_summary(path: tuple[tuple[int, int], ...],
                        relations: dict[tuple[int, int], int | None]) -> int:
    parity = 0
    for edge in path:
        bit = relations[edge]
        if bit is None:
            raise ValueError("path contains an absent relation")
        parity ^= bit
    return -1 if parity else +1


def main() -> None:
    signed_configurations = 0
    roundtrip_checks = 0
    path_summary_checks = 0
    presence_classes: dict[tuple[bool, ...], int] = {}

    for values in itertools.product((None, -1, +1), repeat=len(EDGES)):
        signed = dict(zip(EDGES, values))
        binary = {edge: encode_relation(value)
                  for edge, value in signed.items()}
        decoded = {edge: decode_relation(value)
                   for edge, value in binary.items()}

        assert decoded == signed
        signed_configurations += 1
        roundtrip_checks += 1

        topology = tuple(value is not None for value in values)
        presence_classes[topology] = presence_classes.get(topology, 0) + 1

        for path in WALKS:
            if all(signed[edge] is not None for edge in path):
                assert signed_path_summary(path, signed) == binary_path_summary(
                    path, binary
                )
                path_summary_checks += 1

    # Presence-only adjacency retains topology but discards each present edge's
    # polarity. Its collisions are counted by the number of sign assignments
    # that map to the same presence pattern.
    max_presence_collision = max(presence_classes.values())
    total_presence_patterns = len(presence_classes)
    assert signed_configurations == 3 ** len(EDGES)
    assert total_presence_patterns == 2 ** len(EDGES)
    assert max_presence_collision == 2 ** len(EDGES)

    result = {
        "status": "PASS",
        "scope": "exhaustive finite encoding audit; not physical validation",
        "nodes": len(tuple(NODES)),
        "directed_nonself_edge_slots": len(EDGES),
        "signed_configurations_including_absence": signed_configurations,
        "typed_binary_roundtrip_checks": roundtrip_checks,
        "compatible_path_summary_checks": path_summary_checks,
        "presence_only_topologies": total_presence_patterns,
        "maximum_signed_configurations_collapsed_by_one_presence_topology":
            max_presence_collision,
        "encoding": {
            "positive_relation": 0,
            "negative_relation": 1,
            "absence": "edge not in relation domain",
            "inverse": "sign = 1 - 2 * bit",
            "path_summary": "(-1) ** (XOR of relation bits)"
        },
        "decision": (
            "Signed and typed-binary relation encodings are bijectively "
            "equivalent for the tested representation and sign-product path "
            "summary. Presence-only adjacency is lossy."
        )
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
