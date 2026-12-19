#!/usr/bin/env python3
"""Ω-Math Audit 004: structural classes from incidence patterns.

Demonstrates iterative color refinement and bipartite role partitions.
No semantic role names are inferred without an anchor.
"""
from collections import deque
import json

def refine_colors(n, edges):
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b); adj[b].add(a)
    colors = [len(adj[v]) for v in range(n)]
    rounds = 0
    while True:
        signatures = [
            (colors[v], tuple(sorted(colors[u] for u in adj[v])))
            for v in range(n)
        ]
        palette = {sig: i for i, sig in enumerate(sorted(set(signatures), key=repr))}
        new = [palette[sig] for sig in signatures]
        same_partition = all(
            (new[i] == new[j]) == (colors[i] == colors[j])
            for i in range(n) for j in range(n)
        )
        rounds += 1
        if same_partition:
            return adj, new, rounds
        colors = new

def bipartition(adj):
    n = len(adj)
    color = [None] * n
    components = []
    for root in range(n):
        if color[root] is not None:
            continue
        color[root] = 0
        queue = deque([root])
        component = []
        while queue:
            v = queue.popleft()
            component.append(v)
            for u in adj[v]:
                if color[u] is None:
                    color[u] = 1 - color[v]
                    queue.append(u)
                elif color[u] == color[v]:
                    return None
        components.append(component)
    return color, components

def inspect(name, n, edges):
    adj, colors, rounds = refine_colors(n, edges)
    part = bipartition(adj)
    result = {
        "vertices": n,
        "edges": len(edges),
        "stable_refinement_classes": len(set(colors)),
        "refinement_rounds": rounds,
        "bipartite": part is not None,
    }
    if part is not None:
        c, components = part
        result["bipartition_sizes"] = [
            sum(x == 0 for x in c), sum(x == 1 for x in c)
        ]
        result["connected_components"] = len(components)
        result["semantic_orientations_without_anchor"] = (
            2 if len(components) == 1 else None
        )
        result["one_role_anchor_fixes_orientation"] = len(components) == 1
    return result

def main():
    cases = {
        "irregular_incidence": (5, ((0,2), (1,2), (1,3), (3,4))),
        "symmetric_four_cycle": (4, ((0,2), (0,3), (1,2), (1,3))),
        "non_bipartite_control": (3, ((0,1), (1,2), (2,0))),
    }
    results = {
        name: inspect(name, n, edges)
        for name, (n, edges) in cases.items()
    }
    checks = {
        "irregular_structure_splits_into_multiple_refinement_classes":
            results["irregular_incidence"]["stable_refinement_classes"] > 1,
        "connected_bipartition_keeps_two_semantic_orientations":
            results["irregular_incidence"]["semantic_orientations_without_anchor"] == 2,
        "symmetric_cycle_is_not_split_by_1wl":
            results["symmetric_four_cycle"]["stable_refinement_classes"] == 1,
        "non_bipartite_control_is_rejected":
            results["non_bipartite_control"]["bipartite"] is False,
    }
    output = {
        "audit": "OMEGA_STRUCTURAL_CLASS_DISCOVERY_AUDIT_004",
        "scope": "finite graph structure; semantic orientation requires an anchor",
        "cases": results,
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
    }
    print(json.dumps(output, indent=2, ensure_ascii=False))
    if output["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
