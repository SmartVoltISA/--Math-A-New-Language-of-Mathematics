#!/usr/bin/env python3
"""Ω Binary Field Rule Discovery & Change Adaptation Probe 002.

Infers an elementary cellular automaton rule from observations only.
The rule number is not provided to the learner. Includes held-out
prediction, a label-shuffle negative control, and a rule-change test.
Standard-library only; deterministic seeds.
"""
from random import Random
from statistics import mean

N = 128
STEPS = 120
TRAIN_SEEDS = range(100, 108)
TEST_SEEDS = range(1000, 1020)
SWITCH_SEEDS = range(5000, 5020)
RULE_A = 110
RULE_B = 30
SWITCH_AT = 60
WINDOW = 20


def step(state, rule):
    n = len(state)
    out = [0] * n
    for i in range(n):
        k = ((state[(i - 1) % n] << 2) |
             (state[i] << 1) |
             state[(i + 1) % n])
        out[i] = (rule >> k) & 1
    return out


def trajectory(seed, rule, steps=STEPS):
    rng = Random(seed)
    states = [[rng.randrange(2) for _ in range(N)]]
    for _ in range(steps - 1):
        states.append(step(states[-1], rule))
    return states


def switched_trajectory(seed):
    rng = Random(seed)
    states = [[rng.randrange(2) for _ in range(N)]]
    for t in range(STEPS - 1):
        rule = RULE_A if t < SWITCH_AT else RULE_B
        states.append(step(states[-1], rule))
    return states


def neighborhood(a, i):
    return ((a[(i - 1) % len(a)] << 2) |
            (a[i] << 1) |
            a[(i + 1) % len(a)])


def collect_pairs(seeds, rule):
    pairs = []
    for seed in seeds:
        states = trajectory(seed, rule)
        for t in range(len(states) - 1):
            for i in range(N):
                pairs.append((neighborhood(states[t], i), states[t + 1][i]))
    return pairs


def infer_rule(pairs):
    counts = [[0, 0] for _ in range(8)]
    for context, target in pairs:
        counts[context][target] += 1
    rule = sum((1 << k) for k, row in enumerate(counts)
               if row[1] > row[0])
    coverage = sum(bool(sum(row)) for row in counts)
    return rule, coverage, counts


def accuracy(rule, pairs):
    return sum(((rule >> k) & 1) == y for k, y in pairs) / len(pairs)


def infer_window(states, start, end):
    pairs = []
    for t in range(start, end):
        for i in range(N):
            pairs.append((neighborhood(states[t], i), states[t + 1][i]))
    return infer_rule(pairs)


def evaluate_switch(seed):
    states = switched_trajectory(seed)
    frozen_pre = frozen_post = adaptive_pre = adaptive_post = 0
    n_pre = n_post = 0
    first_detect = None

    # At forecast time t, only transitions strictly before t are observable.
    for t in range(1, len(states) - 1):
        frozen_pred = step(states[t], RULE_A)
        frozen_ok = sum(a == b for a, b in zip(frozen_pred, states[t + 1]))

        start = max(0, t - WINDOW)
        inferred, _, _ = infer_window(states, start, t)
        if inferred == RULE_B and first_detect is None:
            first_detect = t

        adaptive_pred = step(states[t], inferred)
        adaptive_ok = sum(a == b for a, b in zip(adaptive_pred, states[t + 1]))

        if t < SWITCH_AT:
            frozen_pre += frozen_ok
            adaptive_pre += adaptive_ok
            n_pre += N
        else:
            frozen_post += frozen_ok
            adaptive_post += adaptive_ok
            n_post += N

    return (frozen_pre / n_pre, frozen_post / n_post,
            adaptive_pre / n_pre, adaptive_post / n_post, first_detect)


def main():
    train = collect_pairs(TRAIN_SEEDS, RULE_A)
    learned, coverage, counts = infer_rule(train)
    test = collect_pairs(TEST_SEEDS, RULE_A)

    frozen_accuracy = accuracy(learned, test)
    persistence = sum(((k >> 1) & 1) == y for k, y in test) / len(test)

    # Negative control: independently permute target labels, breaking
    # the mapping from local neighborhood to next-state bit.
    labels = [y for _, y in train]
    Random(999).shuffle(labels)
    shuffled_pairs = [(train[i][0], labels[i]) for i in range(len(train))]
    shuffled_rule, _, _ = infer_rule(shuffled_pairs)
    shuffled_accuracy = accuracy(shuffled_rule, test)

    switch_results = [evaluate_switch(seed) for seed in SWITCH_SEEDS]

    print("training_transitions", len(train))
    print("heldout_transitions", len(test))
    print("learned_rule_integer", learned)
    print("learned_rule_bits_low_to_high",
          [(learned >> k) & 1 for k in range(8)])
    print("neighborhood_coverage", coverage)
    print("heldout_accuracy", frozen_accuracy)
    print("persistence_baseline", persistence)
    print("negative_control_rule", shuffled_rule)
    print("negative_control_accuracy", shuffled_accuracy)
    print("switch_test_seeds", len(switch_results))
    print("frozen_pre_change_accuracy", mean(r[0] for r in switch_results))
    print("frozen_post_change_accuracy", mean(r[1] for r in switch_results))
    print("adaptive_pre_change_accuracy", mean(r[2] for r in switch_results))
    print("adaptive_post_change_accuracy", mean(r[3] for r in switch_results))
    delays = [r[4] - SWITCH_AT for r in switch_results if r[4] is not None]
    print("detected_changes", len(delays))
    print("mean_detection_delay", mean(delays))
    print("detection_steps", [r[4] for r in switch_results])


if __name__ == "__main__":
    main()
