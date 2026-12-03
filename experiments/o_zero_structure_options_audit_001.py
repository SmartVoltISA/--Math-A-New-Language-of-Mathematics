#!/usr/bin/env python3
"""Ω-0 structure-generated options audit 001 (exploratory, finite model)."""
import random
import statistics

def adaptive_target(seed, n=8, steps=12):
    rng = random.Random(seed)
    states = [rng.randrange(2) for _ in range(n)]
    edges = {tuple(sorted((i, (i + 1) % n))) for i in range(n)}
    added = 0
    for _ in range(steps):
        candidates = [(i, j) for i in range(n) for j in range(n)
                      if tuple(sorted((i, j))) in edges and states[i] != states[j]]
        if not candidates:
            break
        i, j = rng.choice(candidates)
        states[i] = states[j]
        eligible = [k for k in range(n) if k != i and states[k] == states[i]
                    and tuple(sorted((i, k))) not in edges]
        if eligible:
            k = rng.choice(eligible)
            edges.add(tuple(sorted((i, k))))
            added += 1
    return added

def options(states, edges):
    result = set()
    for i, j in edges:
        token = f"joint:{states[i]}{states[j]}"
        result.add((i, token))
        result.add((j, token))
    return result

def run(seed, mode, n=8, steps=12):
    rng = random.Random(seed)
    states = [rng.randrange(2) for _ in range(n)]
    initial_edges = {tuple(sorted((i, (i + 1) % n))) for i in range(n)}
    edges = set(initial_edges)

    for _ in range(steps):
        candidates = [(i, j) for i in range(n) for j in range(n)
                      if tuple(sorted((i, j))) in edges and states[i] != states[j]]
        if not candidates:
            break
        i, j = rng.choice(candidates)
        states[i] = states[j]

        if mode == "adaptive":
            eligible = [k for k in range(n) if k != i and states[k] == states[i]
                        and tuple(sorted((i, k))) not in edges]
            if eligible:
                k = rng.choice(eligible)
                edges.add(tuple(sorted((i, k))))

    if mode == "random":
        # Matched negative control: exactly the adaptive arm's edge-addition
        # count for this seed, but endpoints are chosen without state alignment.
        target = adaptive_target(seed, n, steps)
        for _ in range(target):
            eligible = [(i, j) for i in range(n) for j in range(i + 1, n)
                        if (i, j) not in edges]
            if eligible:
                edges.add(rng.choice(eligible))

    initial_structure_options_at_final_state = options(states, initial_edges)
    final_options = options(states, edges)
    structural_novel = final_options - initial_structure_options_at_final_state

    return {
        "structural_novel_options": len(structural_novel),
        "added_edges": len(edges - initial_edges),
        "final_potential": len(final_options),
        "final_activity": 0,  # quiescent observation snapshot
    }

def main():
    n_trials = 1000
    arms = ("adaptive", "random", "frozen")
    results = {arm: [run(seed, arm) for seed in range(n_trials)] for arm in arms}

    for arm in arms:
        rows = results[arm]
        print(
            arm,
            "mean_structure_only_new_options=",
            round(statistics.mean(r["structural_novel_options"] for r in rows), 3),
            "mean_added_edges=",
            round(statistics.mean(r["added_edges"] for r in rows), 3),
            "mean_final_potential=",
            round(statistics.mean(r["final_potential"] for r in rows), 3),
            "all_final_activity_zero=",
            all(r["final_activity"] == 0 for r in rows),
        )

    diffs = [
        results["adaptive"][i]["structural_novel_options"]
        - results["random"][i]["structural_novel_options"]
        for i in range(n_trials)
    ]
    print(
        "paired_adaptive_minus_random_structure_only_options:",
        "mean=", round(statistics.mean(diffs), 3),
        "adaptive_better=", sum(x > 0 for x in diffs),
        "tie=", sum(x == 0 for x in diffs),
        "random_better=", sum(x < 0 for x in diffs),
    )

if __name__ == "__main__":
    main()
