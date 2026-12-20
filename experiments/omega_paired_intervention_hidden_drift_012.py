#!/usr/bin/env python3
"""Ω-012: robustness of paired interventions under latent-state drift.

Compares paired single-observed-bit interventions with hidden state held
fixed versus independently drifting before the intervention branch.
Adds measurement noise, missingness, and changing graph/rules across epochs.
Standard library only; deterministic seeds.
"""
import random
import json

N_OBS, N_LAT = 6, 2
N = N_OBS + N_LAT
SEED = 12012
TRIALS_PER_EPOCH = 2500
NOISE = 0.02
MISSING = 0.05
DRIFT_PROB = 0.15
EPOCHS = 3


def truth_table(rng, arity):
    return tuple(rng.randrange(2) for _ in range(1 << arity))


def eval_rule(bits, table):
    index = sum(bit << k for k, bit in enumerate(bits))
    return table[index]


def build_regimes():
    rng = random.Random(SEED)
    regimes = []
    for _ in range(EPOCHS):
        rules = {}
        for target in range(N):
            pool = [j for j in range(N) if j != target]
            rng.shuffle(pool)
            arity = rng.choice((1, 2, 3))
            sources = tuple(sorted(pool[:arity]))
            rules[target] = (sources, truth_table(rng, arity))
        regimes.append(rules)
    return regimes


def transition(state, rules):
    nxt = [0] * N
    for target, (sources, table) in rules.items():
        nxt[target] = eval_rule([state[j] for j in sources], table)
    return tuple(nxt)


def observe(bit, rng):
    if rng.random() < MISSING:
        return None
    if rng.random() < NOISE:
        return 1 - bit
    return bit


def run_epoch(rules, epoch, stable_hidden, rng):
    true_edges = {
        (source, target)
        for target, (sources, _) in rules.items() if target < N_OBS
        for source in sources if source < N_OBS
    }
    effect_counts = {
        (source, target): [0, 0]
        for source in range(N_OBS) for target in range(N_OBS)
    }
    for _ in range(TRIALS_PER_EPOCH):
        base = tuple(rng.randrange(2) for _ in range(N))
        baseline = transition(base, rules)
        for source in range(N_OBS):
            altered = list(base)
            altered[source] ^= 1
            if not stable_hidden:
                for hidden in range(N_OBS, N):
                    if rng.random() < DRIFT_PROB:
                        altered[hidden] ^= 1
            changed = transition(tuple(altered), rules)
            for target in range(N_OBS):
                a = observe(baseline[target], rng)
                b = observe(changed[target], rng)
                if a is None or b is None:
                    continue
                effect_counts[source, target][1] += 1
                if a != b:
                    effect_counts[source, target][0] += 1

    inferred = set()
    for pair, (changed, total) in effect_counts.items():
        if total and changed / total > 0.08:
            inferred.add(pair)

    tp = len(inferred & true_edges)
    fp = len(inferred - true_edges)
    fn = len(true_edges - inferred)
    precision = tp / (tp + fp) if tp + fp else 1.0
    recall = tp / (tp + fn) if tp + fn else 1.0
    return {
        "epoch": epoch,
        "true_visible_edges": len(true_edges),
        "inferred_edges": len(inferred),
        "true_positive": tp,
        "false_positive": fp,
        "false_negative": fn,
        "precision": round(precision, 4),
        "recall": round(recall, 4),
        "exact_graph": inferred == true_edges,
    }


def main():
    regimes = build_regimes()
    stable_rng = random.Random(SEED + 100)
    drift_rng = random.Random(SEED + 200)
    stable = [
        run_epoch(rules, epoch, True, stable_rng)
        for epoch, rules in enumerate(regimes)
    ]
    drift = [
        run_epoch(rules, epoch, False, drift_rng)
        for epoch, rules in enumerate(regimes)
    ]
    true_graphs = [
        {
            (source, target)
            for target, (sources, _) in rules.items() if target < N_OBS
            for source in sources if source < N_OBS
        }
        for rules in regimes
    ]
    changes = [
        len(true_graphs[i - 1] ^ true_graphs[i])
        for i in range(1, EPOCHS)
    ]
    print(json.dumps({
        "protocol": {
            "observed_nodes": N_OBS,
            "latent_nodes": N_LAT,
            "epochs": EPOCHS,
            "trials_per_epoch": TRIALS_PER_EPOCH,
            "measurement_noise": NOISE,
            "missing_measurements": MISSING,
            "hidden_state_drift_probability_per_latent_bit": DRIFT_PROB,
            "stable_condition": "hidden bits held fixed within each intervention pair",
            "drift_condition": "each latent bit independently flips with 15% probability before intervention branch",
            "mechanisms": "random Boolean truth tables, 1-3 inputs",
            "time_change": "new independently generated graph and rules each epoch",
            "effect_threshold": 0.08,
        },
        "stable_hidden_results": stable,
        "hidden_drift_results": drift,
        "true_graph_symmetric_difference_between_epochs": changes,
    }, indent=2))


if __name__ == "__main__":
    main()
