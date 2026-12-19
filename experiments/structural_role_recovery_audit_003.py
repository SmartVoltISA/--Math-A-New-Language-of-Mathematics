#!/usr/bin/env python3
"""Ω-Math Audit 003: structural role recovery and identifiability.

Standard-library only. This tests formal representations, not physical ontology.
"""
from itertools import product
import json

def bipartite_colorings(edges, n):
    colors = []
    for assignment in product((0, 1), repeat=n):
        if all(assignment[a] != assignment[b] for a, b in edges):
            colors.append(assignment)
    return colors

def main():
    # A four-cycle incidence graph: two entity-side and two relation-side
    # vertices, each incident to two vertices of the opposite role.
    c4 = ((0, 2), (0, 3), (1, 2), (1, 3))
    colorings = bipartite_colorings(c4, 4)
    canonical = set(colorings)
    # Color labels are arbitrary: swapping the two classes preserves all
    # unlabeled incidence observations.
    swap_pairs = sum(1 for c in colorings if tuple(1-x for x in c) in canonical)
    unique_up_to_swap = len({min(c, tuple(1-x for x in c)) for c in colorings})

    # With one externally anchored role (vertex 0 is known to be an entity),
    # the same incidence structure has a unique role assignment.
    anchored = [c for c in colorings if c[0] == 0]
    anchored_unique = len(anchored) == 1

    # Flat untyped payload collision: the same bit sequence can be read as
    # two entity states or as two relation-polarity bits under Audit 002's map.
    flat_payload = (0, 1)
    interpretation_a = {"role": "entity_state", "values": list(flat_payload)}
    interpretation_b = {"role": "relation_bit", "values": list(flat_payload),
                        "decoded_signs": [1 - 2*b for b in flat_payload]}
    flat_collision = tuple(interpretation_a["values"]) == tuple(interpretation_b["values"])

    result = {
        "audit": "OMEGA_ROLE_RECOVERY_AUDIT_003",
        "scope": "formal identifiability in finite encodings; not physical ontology",
        "c4_incidence_edges": [list(e) for e in c4],
        "unlabeled_bipartite_role_assignments": len(colorings),
        "role_assignments_up_to_global_swap": unique_up_to_swap,
        "global_role_swap_preserves_observation": swap_pairs == len(colorings),
        "anchored_role_assignments": len(anchored),
        "unique_after_one_role_anchor": anchored_unique,
        "flat_binary_payload": list(flat_payload),
        "flat_payload_has_distinct_semantic_interpretations": flat_collision,
        "checks": {
            "unanchored_role_not_identifiable": len(colorings) > 1,
            "anchor_restores_unique_partition": anchored_unique,
            "flat_bits_alone_do_not_identify_semantic_role": flat_collision
        }
    }
    result["status"] = "PASS" if all(result["checks"].values()) else "FAIL"
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
