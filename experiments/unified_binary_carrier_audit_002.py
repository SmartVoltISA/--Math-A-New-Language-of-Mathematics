#!/usr/bin/env python3
"""Exhaustive audit of a shared binary carrier with role-typed semantics.

This tests a representation refactor, not a claim about physical ontology.
Entity and relation values share the carrier {0,1}, but their semantic roles
remain explicit (by field/type context). Relation absence remains outside the
relation-value domain.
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


def encode_entity(state: int) -> int:
    if state not in (0, 1):
        raise ValueError("entity state must be 0 or 1")
    return state


def decode_entity(bit: int) -> int:
    return encode_entity(bit)


def encode_relation(sign: int | None) -> int | None:
    if sign is None:
        return None
    if sign not in (-1, +1):
        raise ValueError("relation sign must be -1, +1, or None")
    return 0 if sign == +1 else 1


def decode_relation(bit: int | None) -> int | None:
    if bit is None:
        return None
    if bit not in (0, 1):
        raise ValueError("relation bit must be 0, 1, or None")
    return +1 if bit == 0 else -1


def sign_product(path, relations):
    result = +1
    for edge in path:
        value = relations[edge]
        if value is None:
            raise ValueError("path contains absent relation")
        result *= value
    return result


def bit_parity_summary(path, relations):
    parity = 0
    for edge in path:
        bit = relations[edge]
        if bit is None:
            raise ValueError("path contains absent relation")
        parity ^= bit
    return -1 if parity else +1


def main():
    configurations = 0
    entity_roundtrips = 0
    entity_pairwise_checks = 0
    relation_roundtrips = 0
    path_semantics_checks = 0
    topology_patterns = set()

    for entity_values in itertools.product((0, 1), repeat=len(tuple(NODES))):
        entity_bits = {node: encode_entity(value)
                       for node, value in zip(NODES, entity_values)}
        decoded_entities = {node: decode_entity(bit)
                            for node, bit in entity_bits.items()}
        assert decoded_entities == dict(zip(NODES, entity_values))
        entity_roundtrips += len(tuple(NODES))

        for left, right in itertools.combinations(NODES, 2):
            assert (entity_values[left] != entity_values[right]) == (
                decoded_entities[left] != decoded_entities[right]
            )
            entity_pairwise_checks += 1

        for relation_values in itertools.product((None, -1, +1),
                                                  repeat=len(EDGES)):
            signed = dict(zip(EDGES, relation_values))
            relation_bits = {
                edge: encode_relation(value)
                for edge, value in signed.items()
            }
            decoded_relations = {
                edge: decode_relation(value)
                for edge, value in relation_bits.items()
            }
            assert decoded_relations == signed
            relation_roundtrips += len(EDGES)
            topology_patterns.add(tuple(v is not None for v in relation_values))
            configurations += 1

            for path in WALKS:
                if all(signed[edge] is not None for edge in path):
                    assert sign_product(path, signed) == bit_parity_summary(
                        path, relation_bits
                    )
                    path_semantics_checks += 1

    result = {
        "status": "PASS",
        "scope": "exhaustive finite representation audit; not physical validation",
        "nodes": len(tuple(NODES)),
        "directed_nonself_edge_slots": len(EDGES),
        "entity_assignments": 2 ** len(tuple(NODES)),
        "relation_assignments_including_absence": 3 ** len(EDGES),
        "combined_configurations": configurations,
        "entity_roundtrip_checks": entity_roundtrips,
        "entity_pairwise_distinction_checks": entity_pairwise_checks,
        "relation_roundtrip_checks": relation_roundtrips,
        "compatible_path_semantics_checks": path_semantics_checks,
        "presence_topologies": len(topology_patterns),
        "untyped_bit_collision_examples": [
            {"raw_bit": 0, "entity_meaning": "entity state 0",
             "relation_meaning": "positive relation +1"},
            {"raw_bit": 1, "entity_meaning": "entity state 1",
             "relation_meaning": "negative relation -1"}
        ],
        "decision": (
            "A single binary carrier {0,1} works when semantic role/type is "
            "retained. Entity and relation fields remain distinguishable. "
            "Removing role/type metadata makes raw bit values ambiguous. "
            "Relation absence remains a domain condition."
        )
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
