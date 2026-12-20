"""Ω-029: Causal-history resilience under message loss and memory damage.

The simulator uses hidden scheduler time to generate asynchronous events.
The recovery layer receives only event IDs, node IDs, and causal parent links.
It never receives timestamps. This tests recovery of surviving causal structure,
not reconstruction of erased event contents or physical elapsed time.
"""
from collections import defaultdict, deque
import numpy as np

def simulate(seed=2901, n_events=2400, n_nodes=4,
             msg_loss=0.15, memory_damage=0.10,
             offline=(900.0, 1200.0)):
    rng = np.random.default_rng(seed)
    rates = np.array([1.0, 0.8, 1.2, 0.9])
    next_t = rng.exponential(1 / rates)
    seq = np.zeros(n_nodes, dtype=int)
    timeline = []
    for _ in range(n_events):
        node = int(np.argmin(next_t))
        t = float(next_t[node])
        if node == 2 and offline[0] <= t < offline[1]:
            next_t[node] = offline[1] + rng.exponential(1 / rates[node])
            continue
        seq[node] += 1
        timeline.append((t, node, f"N{node}:{seq[node]}"))
        next_t[node] += rng.exponential(1 / rates[node])

    bynode = defaultdict(list)
    for t, node, eid in timeline:
        bynode[node].append((t, eid))

    parents = defaultdict(set)
    for stream in bynode.values():
        for j in range(1, len(stream)):
            parents[stream[j][1]].add(stream[j-1][1])

    msg_rng = np.random.default_rng(seed + 1)
    messages = []
    for t, src, eid in timeline:
        dst = (src + 1) % n_nodes
        delivery_t = t + msg_rng.exponential(4.0)
        receiver_stream = bynode[dst]
        lo, hi = 0, len(receiver_stream)
        while lo < hi:
            mid = (lo + hi) // 2
            if receiver_stream[mid][0] < delivery_t:
                lo = mid + 1
            else:
                hi = mid
        if lo < len(receiver_stream):
            messages.append((eid, receiver_stream[lo][1]))

    delivered = 0
    for parent, child in messages:
        if msg_rng.random() >= msg_loss:
            parents[child].add(parent)
            delivered += 1

    all_ids = {eid for _, _, eid in timeline}
    damage_rng = np.random.default_rng(seed + 2)
    n_deleted = int(memory_damage * len(all_ids))
    deleted = set(damage_rng.choice(list(all_ids), size=n_deleted, replace=False)) if n_deleted else set()
    retained = all_ids - deleted
    edges = {(p, c) for c, ps in parents.items()
             for p in ps if p in retained and c in retained}

    indeg = {u: 0 for u in retained}
    adj = defaultdict(list)
    for p, c in edges:
        adj[p].append(c)
        indeg[c] += 1
    queue = deque(u for u, d in indeg.items() if d == 0)
    visited = 0
    while queue:
        u = queue.popleft()
        visited += 1
        for v in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                queue.append(v)

    undirected = defaultdict(set)
    for a, b in edges:
        undirected[a].add(b)
        undirected[b].add(a)
    seen, components = set(), 0
    for u in retained:
        if u not in seen:
            components += 1
            stack = [u]
            seen.add(u)
            while stack:
                x = stack.pop()
                for y in undirected[x]:
                    if y not in seen:
                        seen.add(y)
                        stack.append(y)

    local_pairs = preserved = 0
    for stream in bynode.values():
        ids = [eid for _, eid in stream]
        for a, b in zip(ids, ids[1:]):
            if a in retained and b in retained:
                local_pairs += 1
                if (a, b) in edges:
                    preserved += 1

    return {
        "generated": len(all_ids),
        "deleted_records": len(deleted),
        "retained_records": len(retained),
        "messages_attempted": len(messages),
        "messages_delivered": delivered,
        "retained_edges": len(edges),
        "acyclic": visited == len(retained),
        "topologically_recovered": visited,
        "components": components,
        "local_link_preservation": preserved / local_pairs if local_pairs else 1.0,
    }

def evaluate():
    conditions = [
        ("clean", 0.00, 0.00),
        ("message_loss_15pct", 0.15, 0.00),
        ("memory_damage_10pct", 0.00, 0.10),
        ("combined_loss_damage", 0.15, 0.10),
        ("severe_damage", 0.30, 0.25),
    ]
    for name, loss, damage in conditions:
        rows = [simulate(2901 + i, msg_loss=loss, memory_damage=damage)
                for i in range(20)]
        print({
            "condition": name,
            "runs": len(rows),
            "acyclic_runs": sum(r["acyclic"] for r in rows),
            "mean_retained_records": round(np.mean([r["retained_records"] for r in rows]), 1),
            "mean_retained_edges": round(np.mean([r["retained_edges"] for r in rows]), 1),
            "mean_components": round(np.mean([r["components"] for r in rows]), 2),
            "mean_local_link_preservation": round(np.mean([r["local_link_preservation"] for r in rows]), 4),
        })

if __name__ == "__main__":
    evaluate()
