#!/usr/bin/env python3
"""Ω Binary Field Robust Inference 004: noisy and missing observations.

Synthetic radius-2 binary cellular process. The learner sees only noisy,
partially missing measurements. It compares candidate radii 0..3, chooses
the smallest model within a fixed validation tolerance of the best score,
and evaluates on independent trajectories against clean next states.
Standard-library only; deterministic seeds.
"""
from random import Random

N = 128
STEPS = 180
TRUE_RADIUS = 2
TRUE_RULE = 2533975088
NOISE_RATE = 0.005
MISSING_RATE = 0.10
CANDIDATE_RADII = (0, 1, 2, 3)
SIMPLICITY_TOLERANCE = 0.001  # absolute accuracy, i.e. 0.1 percentage point
TRAIN_SEEDS = range(100, 130)
VALIDATION_SEEDS = range(500, 510)
TEST_SEEDS = range(1000, 1020)


def transition(state, rule=TRUE_RULE, radius=TRUE_RADIUS):
    result = []
    for i in range(N):
        context = 0
        for offset in range(-radius, radius + 1):
            context = (context << 1) | state[(i + offset) % N]
        result.append((rule >> context) & 1)
    return result


def trajectory(seed):
    rng = Random(seed)
    states = [[rng.randrange(2) for _ in range(N)]]
    for _ in range(STEPS - 1):
        states.append(transition(states[-1]))
    return states


def observe(state, seed, t):
    rng = Random(seed * 1000003 + t * 9176 + 31)
    observed = []
    for bit in state:
        if rng.random() < MISSING_RATE:
            observed.append(None)
        elif rng.random() < NOISE_RATE:
            observed.append(1 - bit)
        else:
            observed.append(bit)
    return observed


def make_dataset(seeds, radius):
    rows = []
    for seed in seeds:
        states = trajectory(seed)
        for t in range(STEPS - 1):
            observed_now = observe(states[t], seed, t)
            observed_next = observe(states[t + 1], seed, t + 1)
            for i, observed_target in enumerate(observed_next):
                if observed_target is None:
                    continue
                context = 0
                complete = True
                for offset in range(-radius, radius + 1):
                    value = observed_now[(i + offset) % N]
                    if value is None:
                        complete = False
                        break
                    context = (context << 1) | value
                if complete:
                    rows.append((context, observed_target, states[t + 1][i]))
    return rows


def infer_rule(rows, radius):
    counts = [[0, 0] for _ in range(1 << (2 * radius + 1))]
    for context, observed_target, _clean_target in rows:
        counts[context][observed_target] += 1
    rule = sum(1 << k for k, pair in enumerate(counts)
               if pair[1] > pair[0])
    coverage = sum(bool(sum(pair)) for pair in counts)
    return rule, coverage


def clean_accuracy(rule, rows):
    return sum(((rule >> context) & 1) == clean_target
               for context, _observed_target, clean_target in rows) / len(rows)


def persistence_accuracy(rows, radius):
    return sum(((context >> radius) & 1) == clean_target
               for context, _observed_target, clean_target in rows) / len(rows)


def main():
    models = {}
    validation_scores = {}
    test_scores = {}
    counts = {}
    for radius in CANDIDATE_RADII:
        train = make_dataset(TRAIN_SEEDS, radius)
        validation = make_dataset(VALIDATION_SEEDS, radius)
        test = make_dataset(TEST_SEEDS, radius)
        rule, coverage = infer_rule(train, radius)
        models[radius] = (rule, coverage)
        validation_scores[radius] = clean_accuracy(rule, validation)
        test_scores[radius] = clean_accuracy(rule, test)
        counts[radius] = (len(train), len(validation), len(test),
                          persistence_accuracy(test, radius))

    best_score = max(validation_scores.values())
    eligible = [r for r in CANDIDATE_RADII
                if best_score - validation_scores[r] <= SIMPLICITY_TOLERANCE]
    selected = min(eligible)

    print("hidden_radius", TRUE_RADIUS)
    print("hidden_rule", TRUE_RULE)
    print("noise_rate", NOISE_RATE, "missing_rate", MISSING_RATE)
    print("train_trajectories", len(TRAIN_SEEDS))
    print("validation_trajectories", len(VALIDATION_SEEDS))
    print("test_trajectories", len(TEST_SEEDS))
    for radius in CANDIDATE_RADII:
        rule, coverage = models[radius]
        n_train, n_val, n_test, persistence = counts[radius]
        print("radius", radius,
              "observed_contexts", coverage,
              "train_examples", n_train,
              "validation_examples", n_val,
              "test_examples", n_test,
              "validation_clean_accuracy", validation_scores[radius],
              "test_clean_accuracy", test_scores[radius],
              "persistence_baseline", persistence,
              "exact_rule_recovery", rule == TRUE_RULE)
    print("best_validation_score", best_score)
    print("simplicity_tolerance", SIMPLICITY_TOLERANCE)
    print("eligible_radii", eligible)
    print("selected_radius", selected)
    print("selected_test_accuracy", test_scores[selected])


if __name__ == "__main__":
    main()
