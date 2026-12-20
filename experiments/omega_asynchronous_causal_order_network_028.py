"""Ω-028: asynchronous causal order in a network of processes.

The simulator uses hidden continuous time only to schedule independent events
and message delivery. The inference layer receives event IDs and causal
message dependencies, never timestamps or a shared step counter.

This tests recovery of a causal partial order, not absolute or total time.
"""
from collections import defaultdict, deque
from bisect import bisect_left
import numpy as np

def run(seed=2801, horizon=5000.0, rates=(1.0, 1.35, 0.72),
        pause=(2100.0, 2900.0)):
    rng = np.random.default_rng(seed)
    n = len(rates)
    timeline = []
    next_times = [rng.exponential(1.0/r) for r in rates]
    seq = [0]*n

    # Hidden event scheduler. Process 1 is paused in a hidden simulator-time
    # interval. No timestamp is passed to the inference stage.
    while min(next_times) < horizon:
        i = int(np.argmin(next_times))
        t = float(next_times[i])
        if i == 1 and pause[0] <= t < pause[1]:
            next_times[i] = pause[1] + rng.exponential(1.0/rates[i])
            continue
        seq[i] += 1
        timeline.append((t, i, f"{i}:{seq[i]}"))
        next_times[i] += rng.exponential(1.0/rates[i])

    by_source = {i: [] for i in range(n)}
    for t, i, event_id in timeline:
        by_source[i].append((t, event_id))

    # Ring communication: each event is sent to the next process.
    # A random delivery latency determines which receiver event records it.
    rng = np.random.default_rng(seed+1)
    dependencies = defaultdict(set)
    for t, source, event_id in timeline:
        destination = (source+1) % n
        delivered_at = t + rng.exponential(3.0)
        receiver_events = by_source[destination]
        j = bisect_left(receiver_events, (delivered_at, ""))
        if j < len(receiver_events):
            dependencies[receiver_events[j][1]].add(event_id)

    # Inference sees only event identifiers and dependency edges.
    nodes = [event_id for _, _, event_id in timeline]
    adjacency = defaultdict(list)
    indegree = {node: 0 for node in nodes}
    edges = []
    for child, parents in dependencies.items():
        for parent in parents:
            adjacency[parent].append(child)
            indegree[child] += 1
            edges.append((parent, child))

    queue = deque(node for node, degree in indegree.items() if degree == 0)
    visited = 0
    while queue:
        node = queue.popleft()
        visited += 1
        for child in adjacency[node]:
            indegree[child] -= 1
            if indegree[child] == 0:
                queue.append(child)

    return {
        "events": len(nodes),
        "events_by_process": [sum(1 for _, source, _ in timeline if source == i)
                              for i in range(n)],
        "causal_edges": len(edges),
        "acyclic": visited == len(nodes),
        "process_1_events_during_pause": sum(
            1 for t, source, _ in timeline
            if source == 1 and pause[0] <= t < pause[1])
    }

def main():
    results = [run(seed=2801+i) for i in range(30)]
    print("runs:", len(results))
    print("acyclic runs:", sum(r["acyclic"] for r in results))
    print("mean events:", round(np.mean([r["events"] for r in results]), 1))
    print("mean causal edges:", round(np.mean([r["causal_edges"] for r in results]), 1))
    print("pause events in process 1:", sum(
        r["process_1_events_during_pause"] for r in results))

if __name__ == "__main__":
    main()
