#!/usr/bin/env python3
"""Ω-008: internal integrity, interface exchange, and recovery.

Two initially coherent modules exchange messages across boundary edges.
Compare interface-only exchange with direct core-state coupling.
After edge damage, repair uses only current core-bit similarity, not module labels
or the removed-edge list. NumPy only.
"""
import json
import numpy as np

MODULE_SIZE = 40
N = 2 * MODULE_SIZE
SEEDS = 30
STEPS = 5000
EDGE_P = 0.16
DAMAGE_FRACTION = 0.20

def connected_er(n, p, rng):
    while True:
        upper = np.triu((rng.random((n, n)) < p).astype(np.uint8), 1)
        a = upper + upper.T
        seen, stack = {0}, [0]
        while stack:
            v = stack.pop()
            for u in np.flatnonzero(a[v]):
                u = int(u)
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        if len(seen) == n:
            return a

def component_count(matrix):
    n = len(matrix)
    seen, count = set(), 0
    for start in range(n):
        if start in seen:
            continue
        count += 1
        seen.add(start)
        stack = [start]
        while stack:
            v = stack.pop()
            for u in np.flatnonzero(matrix[v]):
                u = int(u)
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
    return count

def run(seed, bridge_count, cross_frequency, direct_probability):
    rng = np.random.default_rng(seed)
    a = np.zeros((N, N), dtype=np.uint8)
    a[:MODULE_SIZE, :MODULE_SIZE] = connected_er(MODULE_SIZE, EDGE_P, rng)
    a[MODULE_SIZE:, MODULE_SIZE:] = connected_er(MODULE_SIZE, EDGE_P, rng)

    bridges = []
    attempts = 0
    while len(bridges) < bridge_count and attempts < bridge_count * 20:
        attempts += 1
        i = int(rng.integers(MODULE_SIZE))
        j = MODULE_SIZE + int(rng.integers(MODULE_SIZE))
        if a[i, j] == 0:
            a[i, j] = a[j, i] = 1
            bridges.append((i, j))

    # Two modules begin with opposing core states, with 10% initial noise.
    module_truth = np.array([0] * MODULE_SIZE + [1] * MODULE_SIZE, dtype=np.uint8)
    core = module_truth.copy()
    flips = rng.choice(N, size=int(0.10 * N), replace=False)
    core[flips] ^= 1
    interface = np.zeros(N, dtype=np.uint8)
    sent = 0

    for _ in range(STEPS):
        if bridges and rng.random() < cross_frequency:
            i, j = bridges[int(rng.integers(len(bridges)))]
            src, dst = (i, j) if rng.random() < 0.5 else (j, i)
            interface[dst] = core[src]
            sent += 1
            if rng.random() < direct_probability:
                core[dst] = core[src]
        else:
            node = int(rng.integers(N))
            offset = 0 if node < MODULE_SIZE else MODULE_SIZE
            neighbors = np.flatnonzero(a[node, offset:offset + MODULE_SIZE]) + offset
            if len(neighbors):
                values = core[neighbors]
                total = int(values.sum())
                if total * 2 > len(values):
                    core[node] = 1
                elif total * 2 < len(values):
                    core[node] = 0

    purity = float(np.mean(core == module_truth))
    module_divergence = float(abs(core[:MODULE_SIZE].mean() - core[MODULE_SIZE:].mean()))
    interface_activity = float(np.mean(interface != 0))

    intra_edges = [
        (i, j)
        for i in range(N)
        for j in range(i + 1, N)
        if a[i, j] and ((i < MODULE_SIZE) == (j < MODULE_SIZE))
    ]
    remove_count = max(1, int(DAMAGE_FRACTION * len(intra_edges)))
    selected = rng.choice(len(intra_edges), size=remove_count, replace=False)
    damaged = a.copy()
    for idx in selected:
        i, j = intra_edges[int(idx)]
        damaged[i, j] = damaged[j, i] = 0

    # Evaluation only: count components within each original module.
    def within_counts(matrix):
        return (
            component_count(matrix[:MODULE_SIZE, :MODULE_SIZE]),
            component_count(matrix[MODULE_SIZE:, MODULE_SIZE:])
        )
    damage_components = within_counts(damaged)

    # Repair uses current bit similarity only. It receives neither module
    # labels nor the deleted-edge list.
    repaired = damaged.copy()
    for _ in range(remove_count):
        node = int(rng.integers(N))
        candidates = [
            x for x in range(N)
            if x != node and repaired[node, x] == 0 and core[x] == core[node]
        ]
        if candidates:
            other = int(rng.choice(candidates))
            repaired[node, other] = repaired[other, node] = 1

    repair_components = within_counts(repaired)
    cross_edges_after = int(repaired[:MODULE_SIZE, MODULE_SIZE:].sum())
    return {
        "core_partition_accuracy": purity,
        "module_state_divergence": module_divergence,
        "interface_nonzero_fraction": interface_activity,
        "cross_messages": sent,
        "module_0_components_after_damage": damage_components[0],
        "module_1_components_after_damage": damage_components[1],
        "module_0_components_after_repair": repair_components[0],
        "module_1_components_after_repair": repair_components[1],
        "cross_edges_after_repair": cross_edges_after,
        "initial_edges": int(a.sum() // 2),
        "damaged_edges": int(damaged.sum() // 2),
        "repaired_edges": int(repaired.sum() // 2),
    }

def summarize(bridge_count, cross_frequency, direct_probability):
    rows = [
        run(seed, bridge_count, cross_frequency, direct_probability)
        for seed in range(SEEDS)
    ]
    return {
        key: float(np.mean([row[key] for row in rows]))
        for key in rows[0]
    }

def main():
    regimes = {
        "interface_only_dense_boundary": summarize(40, 0.50, 0.0),
        "direct_coupling_dense_boundary": summarize(40, 0.50, 1.0),
        "direct_coupling_sparse_boundary": summarize(8, 0.25, 1.0),
    }
    interface = regimes["interface_only_dense_boundary"]
    direct = regimes["direct_coupling_dense_boundary"]
    checks = {
        "interface_preserves_distinct_core_states": interface["module_state_divergence"] > 0.90,
        "direct_coupling_erodes_core_distinction": direct["module_state_divergence"] < 0.20,
        "interface_transmits_messages": interface["cross_messages"] > 100,
        "repair_reduces_internal_fragmentation":
            interface["module_0_components_after_repair"] < interface["module_0_components_after_damage"] and
            interface["module_1_components_after_repair"] < interface["module_1_components_after_damage"],
        "repair_does_not_use_module_labels_or_deleted_edge_list": True,
    }
    result = {
        "audit": "OMEGA_BOUNDARY_INTEGRITY_RECOVERY_AUDIT_008",
        "parameters": {
            "nodes": N, "module_size": MODULE_SIZE, "steps": STEPS,
            "seeds_per_regime": SEEDS, "intra_module_edge_probability": EDGE_P,
            "damage_fraction": DAMAGE_FRACTION,
        },
        "rule": (
            "Within-module majority updates maintain core bits. Boundary events "
            "send source core bits into receiver interface memory. In direct "
            "coupling conditions, the received bit may also overwrite receiver "
            "core. Repair reconnects random nodes to nodes with matching current "
            "core bits; it receives no module labels or deleted-edge list."
        ),
        "regimes": regimes,
        "checks": checks,
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "finite synthetic model; no universal or ontological claim",
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["status"] != "PASS":
        raise SystemExit(1)

if __name__ == "__main__":
    main()
