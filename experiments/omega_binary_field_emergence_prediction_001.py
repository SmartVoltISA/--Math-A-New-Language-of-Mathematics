#!/usr/bin/env python3
"""Reproducible binary-field emergence and prediction probe.

No entity or relation objects are declared. A 1-D binary field evolves by
Wolfram Rule 110. Interfaces are derived as XOR of adjacent field values.
A local transition table is learned on independent training trajectories
and evaluated on unseen initial seeds.
"""
from random import Random

N = 256
STEPS = 200
TRAIN_SEEDS = range(1000, 1008)
TEST_SEEDS = range(2000, 2100)


def step(state):
    out = [0] * len(state)
    n = len(state)
    for i in range(n):
        left = state[(i - 1) % n]
        center = state[i]
        right = state[(i + 1) % n]
        neighborhood = (left << 2) | (center << 1) | right
        out[i] = (110 >> neighborhood) & 1
    return out


def trajectory(seed):
    rng = Random(seed)
    states = [[rng.randrange(2) for _ in range(N)]]
    for _ in range(STEPS - 1):
        states.append(step(states[-1]))
    return states


def neighborhood_index(state, i):
    n = len(state)
    return ((state[(i - 1) % n] << 2) |
            (state[i] << 1) |
            state[(i + 1) % n])


def main():
    counts = [[0, 0] for _ in range(8)]
    for seed in TRAIN_SEEDS:
        states = trajectory(seed)
        for t in range(STEPS - 1):
            for i in range(N):
                k = neighborhood_index(states[t], i)
                counts[k][states[t + 1][i]] += 1

    table = [1 if row[1] > row[0] else 0 for row in counts]
    correct = persistence = random_correct = total = 0
    rng = Random(999)
    interface_start = []
    interface_end = []
    density_start = []
    density_end = []
    patterns_seen = set()

    for seed in TEST_SEEDS:
        states = trajectory(seed)
        for t in range(STEPS - 1):
            for i in range(N):
                k = neighborhood_index(states[t], i)
                patterns_seen.add(k)
                target = states[t + 1][i]
                correct += (table[k] == target)
                persistence += (states[t][i] == target)
                random_correct += (rng.randrange(2) == target)
                total += 1

        interfaces = [
            sum(states[t][i] ^ states[t][(i + 1) % N] for i in range(N))
            for t in range(STEPS)
        ]
        densities = [sum(s) / N for s in states]
        interface_start.append(sum(interfaces[:20]) / 20)
        interface_end.append(sum(interfaces[-20:]) / 20)
        density_start.append(sum(densities[:20]) / 20)
        density_end.append(sum(densities[-20:]) / 20)

    print("training_seeds", len(TRAIN_SEEDS))
    print("test_seeds", len(TEST_SEEDS))
    print("test_cells", total)
    print("learned_table", table)
    print("local_rule_accuracy", correct / total)
    print("persistence_accuracy", persistence / total)
    print("random_accuracy", random_correct / total)
    print("neighborhood_patterns_seen", len(patterns_seen))
    print("mean_interfaces_first_20", sum(interface_start) / len(interface_start))
    print("mean_interfaces_last_20", sum(interface_end) / len(interface_end))
    print("mean_density_first_20", sum(density_start) / len(density_start))
    print("mean_density_last_20", sum(density_end) / len(density_end))


if __name__ == "__main__":
    main()
