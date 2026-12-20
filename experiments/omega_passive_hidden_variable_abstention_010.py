#!/usr/bin/env python3
"""Ω-010: passive-observation identifiability and principled abstention.

No per-step active probing. Multiple independent initial conditions generate
autonomous trajectories. The learner sees six channels and is not told that
the generator contains two additional latent channels.
"""
import itertools
import json
import random

OBS, LAT, TRAJ, STEPS, MAX_ARITY = 6, 2, 120, 80, 3
SEED, CONFIDENCE = 101010, 0.92


def eval_bits(bits, table):
    index = sum((bit << k) for k, bit in enumerate(bits))
    return table[index]


def make_rules(seed):
    rng = random.Random(seed)
    rules = {}
    for target in range(OBS + LAT):
        pool = [j for j in range(OBS + LAT) if j != target]
        rng.shuffle(pool)
        arity = rng.choice([1, 2, 3])
        sources = tuple(sorted(pool[:arity]))
        table = tuple(rng.randrange(2) for _ in range(1 << arity))
        rules[target] = (sources, table)
    return rules


def simulate(rules, seed):
    rng = random.Random(seed)
    trajectories = []
    for _ in range(TRAJ):
        state = [rng.randrange(2) for _ in range(OBS + LAT)]
        sequence = []
        for _step in range(STEPS):
            sequence.append(state[:])
            next_state = [0] * (OBS + LAT)
            for target, (sources, table) in rules.items():
                next_state[target] = eval_bits(
                    [state[j] for j in sources], table
                )
            state = next_state
        trajectories.append(sequence)
    return trajectories


def infer_target(rows, target):
    # Split by whole trajectories to prevent adjacent-time leakage.
    train = [row for tr, group in enumerate(rows) if tr < 80 for row in group]
    validation = [row for tr, group in enumerate(rows)
                  if 80 <= tr < 100 for row in group]
    test = [row for tr, group in enumerate(rows) if tr >= 100 for row in group]
    candidates = []
    other_observed = [j for j in range(OBS) if j != target]

    for arity in range(MAX_ARITY + 1):
        for sources in itertools.combinations(other_observed, arity):
            counts = [[0, 0] for _ in range(1 << arity)]
            for x, y in train:
                index = sum((x[j] << k) for k, j in enumerate(sources))
                counts[index][y] += 1
            table = tuple(1 if ones > zeros else 0
                          for zeros, ones in counts)
            usable = [(x, y) for x, y in validation]
            score = sum(
                eval_bits([x[j] for j in sources], table) == y
                for x, y in usable
            ) / len(usable)
            candidates.append((score, -arity, sources, table))

    candidates.sort(reverse=True)
    best = candidates[0]
    near_best = [candidate for candidate in candidates
                 if best[0] - candidate[0] <= 0.005]

    def predictions(candidate):
        _, _, sources, table = candidate
        return tuple(eval_bits([x[j] for j in sources], table)
                     for x, _y in test)

    disagreement = len({predictions(c) for c in near_best}) > 1
    score, _neg_arity, sources, table = best
    test_accuracy = sum(
        eval_bits([x[j] for j in sources], table) == y
        for x, y in test
    ) / len(test)

    status = ("IDENTIFIED" if score >= CONFIDENCE and not disagreement
              else "ABSTAIN")
    return {
        "status": status,
        "validation_accuracy": round(score, 4),
        "test_accuracy": round(test_accuracy, 4),
        "inferred_observed_inputs": list(sources),
        "inferred_arity": len(sources),
        "near_best_models": len(near_best),
        "near_model_prediction_disagreement": disagreement,
    }


def main():
    rules = make_rules(SEED + 1)
    trajectories = simulate(rules, SEED + 2)
    results = []
    for target in range(OBS):
        rows = [
            [(sequence[t][:OBS], sequence[t + 1][target])
             for t in range(STEPS - 1)]
            for sequence in trajectories
        ]
        results.append(infer_target(rows, target))

    # Generator truth is printed separately for audit, never passed to learner.
    audit_truth = {
        str(i): {"sources": list(rules[i][0]), "arity": len(rules[i][0])}
        for i in range(OBS)
    }
    hidden_parent_flags = {
        str(i): any(source >= OBS for source in rules[i][0])
        for i in range(OBS)
    }
    identified = sum(r["status"] == "IDENTIFIED" for r in results)
    print(json.dumps({
        "protocol": {
            "observed_nodes": OBS,
            "hidden_nodes_in_generator": LAT,
            "trajectories": TRAJ,
            "steps_per_trajectory": STEPS,
            "transitions": TRAJ * (STEPS - 1),
            "input_mode": "passive autonomous trajectories; no per-step probing",
            "learner_given_hidden_count": False,
            "candidate_arity": "0..3 observed parents",
            "abstention_threshold": CONFIDENCE,
            "initial_conditions": "independent random initial states",
        },
        "inference": results,
        "audit_truth": audit_truth,
        "hidden_parent_flags": hidden_parent_flags,
        "summary": {
            "identified": identified,
            "abstained": OBS - identified,
            "identified_nodes_without_hidden_parents": sum(
                results[i]["status"] == "IDENTIFIED"
                and not hidden_parent_flags[str(i)] for i in range(OBS)
            ),
            "nodes_with_hidden_parents": sum(hidden_parent_flags.values()),
        },
    }, indent=2))


if __name__ == "__main__":
    main()
