#!/usr/bin/env python3
"""Ω-007: adaptive binary interaction and endogenous community formation.

Adaptive voter model on an initially connected random graph.
No group labels or target partition are supplied.
Uses NumPy only.
"""
import json
import numpy as np

N = 80
P_EDGE = 0.08
STEPS = 12000
SEEDS = 12

def connected_initial_graph(rng):
    while True:
        a = np.zeros((N, N), dtype=np.uint8)
        upper = np.triu(rng.random((N, N)) < P_EDGE, 1).astype(np.uint8)
        a = upper + upper.T
        seen = {0}
        stack = [0]
        while stack:
            v = stack.pop()
            for u in np.flatnonzero(a[v]):
                u = int(u)
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        if len(seen) == N:
            return a

def components(adj):
    seen = set()
    groups = []
    for v in range(N):
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        group = []
        while stack:
            x = stack.pop()
            group.append(x)
            for y in adj[x]:
                if y not in seen:
                    seen.add(y)
                    stack.append(y)
        groups.append(group)
    return groups

def run(seed, p_rewire, mutation=0.0):
    rng = np.random.default_rng(seed)
    a = connected_initial_graph(rng)
    adj = [set(np.flatnonzero(a[i]).tolist()) for i in range(N)]
    edges = [(i, j) for i in range(N) for j in adj[i] if i < j]
    initial_edge_count = len(edges)
    state = rng.integers(0, 2, N, dtype=np.uint8)

    for _ in range(STEPS):
        if rng.random() < mutation:
            i = int(rng.integers(N))
            state[i] ^= 1
            continue
        if not edges:
            break
        index = int(rng.integers(len(edges)))
        i, j = edges[index]
        if state[i] == state[j]:
            continue
        if rng.random() < p_rewire:
            a_node, b_node = (i, j) if rng.random() < 0.5 else (j, i)
            candidates = [
                k for k in range(N)
                if k != a_node and k not in adj[a_node] and state[k] == state[a_node]
            ]
            if candidates:
                k = int(rng.choice(candidates))
                adj[a_node].remove(b_node)
                adj[b_node].remove(a_node)
                adj[a_node].add(k)
                adj[k].add(a_node)
                edges[index] = (min(a_node, k), max(a_node, k))
        else:
            if rng.random() < 0.5:
                state[i] = state[j]
            else:
                state[j] = state[i]

    groups = components(adj)
    nontrivial = [g for g in groups if len(g) > 1]
    purities = [
        max(int(np.sum(state[g] == 0)), int(np.sum(state[g] == 1))) / len(g)
        for g in nontrivial
    ]
    return {
        "components": len(groups),
        "largest_component": max(map(len, groups)),
        "isolates": sum(len(g) == 1 for g in groups),
        "mean_nontrivial_component_purity": float(np.mean(purities)) if purities else 0.0,
        "minority_state_fraction": float(min(np.mean(state == 0), np.mean(state == 1))),
        "initial_edges": initial_edge_count,
        "final_edges": len(edges),
    }

def summarize(p_rewire, mutation=0.0):
    rows = [run(seed, p_rewire, mutation) for seed in range(SEEDS)]
    return {key: float(np.mean([row[key] for row in rows])) for key in rows[0]}

def main():
    regimes = {
        "copy_only_p0": summarize(0.0),
        "mixed_p25": summarize(0.25),
        "mixed_p50": summarize(0.50),
        "rewire_dominant_p75": summarize(0.75),
        "rewire_dominant_with_low_mutation": summarize(0.75, mutation=0.0002),
        "rewire_dominant_with_higher_mutation": summarize(0.75, mutation=0.001),
    }
    checks = {
        "initial_edge_count_conserved": all(
            abs(v["initial_edges"] - v["final_edges"]) < 1e-9
            for v in regimes.values()
        ),
        "rewire_dominant_forms_multiple_components":
            regimes["rewire_dominant_p75"]["components"] > 1.5,
        "rewire_dominant_components_are_state_pure":
            regimes["rewire_dominant_p75"]["mean_nontrivial_component_purity"] > 0.95,
        "copy_only_remains_one_component":
            abs(regimes["copy_only_p0"]["components"] - 1.0) < 1e-9,
        "low_mutation_retains_more_order_than_higher_mutation":
            regimes["rewire_dominant_with_low_mutation"]["mean_nontrivial_component_purity"] >
            regimes["rewire_dominant_with_higher_mutation"]["mean_nontrivial_component_purity"],
    }
    result = {
        "audit": "OMEGA_ADAPTIVE_BINARY_COMMUNITY_AUDIT_007",
        "parameters": {
            "nodes": N, "initial_edge_probability": P_EDGE,
            "updates_per_run": STEPS, "independent_seeds_per_regime": SEEDS,
            "initial_graph_connected": True,
        },
        "rule": (
            "Choose a discordant edge. With probability p_rewire, detach one endpoint "
            "and reconnect it to a non-neighbor with the same current binary state; "
            "otherwise one endpoint copies the other's state. Optional mutation flips "
            "a randomly selected node bit."
        ),
        "regimes": regimes,
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "finite adaptive-voter simulation; not a universal or novel-law claim",
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
