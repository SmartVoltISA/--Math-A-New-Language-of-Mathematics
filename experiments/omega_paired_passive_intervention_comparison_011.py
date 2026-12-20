#!/usr/bin/env python3
"""Ω-011: paired passive-observation and intervention comparison.

Synthetic benchmark with 6 observed and 2 latent binary nodes.
Passive trajectories are compared with paired single-variable interventions.
The hidden state is held fixed within each intervention pair.
Standard library only; deterministic seeds.
"""
import itertools
import random
import statistics
import json

OBS, HIDDEN = 6, 2
N = OBS + HIDDEN
SEED = 11011
TRAJECTORIES, STEPS = 160, 50
ACTIVE_PAIRS = 5000
MAX_ARITY = 3


def evaluate(bits, table):
    index = sum(bit << k for k, bit in enumerate(bits))
    return table[index]


def make_rule(rng, arity):
    while True:
        table = tuple(rng.randrange(2) for _ in range(1 << arity))
        essential = all(
            any(table[p] != table[p ^ (1 << k)]
                for p in range(1 << arity))
            for k in range(arity)
        )
        if essential:
            return table


def build_system():
    rng = random.Random(SEED)
    rules = {}
    for target in range(N):
        candidates = [j for j in range(N) if j != target]
        rng.shuffle(candidates)
        arity = rng.choice((1, 2, 3))
        sources = tuple(sorted(candidates[:arity]))
        rules[target] = (sources, make_rule(rng, arity))
    return rules


def transition(state, rules):
    result = []
    for target in range(N):
        sources, table = rules[target]
        result.append(evaluate([state[j] for j in sources], table))
    return tuple(result)


def passive_data(rules):
    rng = random.Random(SEED + 1)
    sequences = []
    rows = []
    for _ in range(TRAJECTORIES):
        state = tuple(rng.randrange(2) for _ in range(N))
        sequence = []
        for _ in range(STEPS):
            nxt = transition(state, rules)
            sequence.append((state[:OBS], nxt[:OBS]))
            rows.append((state[:OBS], nxt[:OBS]))
            state = nxt
        sequences.append(sequence)
    return sequences, rows


def fit_target(rows, target, seed):
    rng = random.Random(seed)
    shuffled = list(rows)
    rng.shuffle(shuffled)
    a, b = int(.6 * len(shuffled)), int(.8 * len(shuffled))
    train, validation, test = shuffled[:a], shuffled[a:b], shuffled[b:]
    candidates = []
    others = [j for j in range(OBS) if j != target]
    for arity in range(MAX_ARITY + 1):
        for sources in itertools.combinations(others, arity):
            counts = [[0, 0] for _ in range(1 << arity)]
            for x, y in train:
                pattern = sum(x[j] << k for k, j in enumerate(sources))
                counts[pattern][y[target]] += 1
            table = tuple(1 if c[1] > c[0] else 0 for c in counts)
            def predict(x):
                return evaluate([x[j] for j in sources], table)
            score = sum(predict(x) == y[target]
                        for x, y in validation) / len(validation)
            candidates.append((score, -arity, sources, table))
    candidates.sort(reverse=True)
    best = candidates[0]
    near = [c for c in candidates if best[0] - c[0] <= .005]
    predictions = {
        tuple(evaluate([x[j] for j in c[2]], c[3]) for x, y in test)
        for c in near
    }
    test_accuracy = sum(
        evaluate([x[j] for j in best[2]], best[3]) == y[target]
        for x, y in test
    ) / len(test)
    return {
        "sources": best[2],
        "validation": best[0],
        "test": test_accuracy,
        "ambiguous": len(predictions) > 1,
        "near_models": len(near),
    }


def paired_interventions(rules):
    rng = random.Random(SEED + 3)
    changes = {(source, target): 0
               for source in range(OBS) for target in range(OBS)}
    trials = {(source, target): 0
              for source in range(OBS) for target in range(OBS)}
    for _ in range(ACTIVE_PAIRS):
        base = tuple(rng.randrange(2) for _ in range(N))
        baseline = transition(base, rules)
        for source in range(OBS):
            altered = list(base)
            altered[source] ^= 1
            outcome = transition(tuple(altered), rules)
            for target in range(OBS):
                changes[source, target] += baseline[target] != outcome[target]
                trials[source, target] += 1
    inferred = {(s, t) for (s, t), count in changes.items() if count > 0}
    return inferred, changes, trials


def main():
    rules = build_system()
    sequences, rows = passive_data(rules)
    passive_models = [
        fit_target(rows, target, SEED + 100 + target)
        for target in range(OBS)
    ]
    passive_edges = {
        (source, target)
        for target, model in enumerate(passive_models)
        for source in model["sources"]
    }
    true_visible_edges = {
        (source, target)
        for target in range(OBS)
        for source in rules[target][0]
        if source < OBS
    }
    intervention_edges, changes, trials = paired_interventions(rules)

    def metrics(predicted):
        tp = len(predicted & true_visible_edges)
        fp = len(predicted - true_visible_edges)
        fn = len(true_visible_edges - predicted)
        return {
            "true_positive": tp, "false_positive": fp, "false_negative": fn,
            "precision": tp / (tp + fp) if tp + fp else 1.0,
            "recall": tp / (tp + fn) if tp + fn else 1.0,
            "exact_visible_graph": predicted == true_visible_edges,
        }

    passive_hidden_targets = [
        target for target in range(OBS)
        if any(source >= OBS for source in rules[target][0])
    ]
    output = {
        "protocol": {
            "observed_nodes": OBS, "latent_nodes": HIDDEN,
            "passive_trajectories": TRAJECTORIES, "steps_per_trajectory": STEPS,
            "passive_transition_samples": len(rows),
            "paired_intervention_base_states": ACTIVE_PAIRS,
            "candidate_visible_parent_count": "0..3",
            "mechanisms": "arbitrary Boolean truth tables with essential inputs",
            "intervention": "flip one observed bit; hold all other observed and latent bits fixed",
            "seeds": "fixed deterministic seeds",
        },
        "passive_prediction_by_target": [
            {"target": i, "selected_sources": list(m["sources"]),
             "validation_accuracy": m["validation"],
             "test_accuracy": m["test"], "ambiguous": m["ambiguous"],
             "near_best_models": m["near_models"]}
            for i, m in enumerate(passive_models)
        ],
        "passive_visible_graph": metrics(passive_edges),
        "paired_intervention_visible_graph": metrics(intervention_edges),
        "hidden_parent_targets": passive_hidden_targets,
        "interpretation": (
            "Passive observational dependencies can include proxies and miss "
            "causal structure. Paired interventions identify direct visible "
            "effects in this synthetic system because latent state is held fixed "
            "within each pair. Latent nodes themselves are not reconstructed."
        ),
    }
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
