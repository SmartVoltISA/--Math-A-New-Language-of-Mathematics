#!/usr/bin/env python3
"""Ω-013: detect context instability before accepting causal edges.

Compares paired interventions with sham pairs. Sham pairs repeat the same
observed input without an intended observed-node intervention. Hidden-state
drift can therefore be estimated from excess sham disagreement.
Standard library only; deterministic seeds.
"""
import random
import statistics
import json

N_OBS, N_HIDDEN = 6, 2
N = N_OBS + N_HIDDEN
SEED = 13013
PAIRS = 4000
DRIFT_PROB = 0.15
NOISE = 0.02
MISSING = 0.05
EPOCHS = 3


def eval_table(bits, table):
    index = sum(bit << k for k, bit in enumerate(bits))
    return table[index]


def make_system(seed):
    rng = random.Random(seed)
    rules = {}
    for target in range(N):
        pool = [j for j in range(N) if j != target]
        rng.shuffle(pool)
        arity = rng.choice((1, 2, 3))
        sources = tuple(sorted(pool[:arity]))
        table = tuple(rng.randrange(2) for _ in range(1 << arity))
        rules[target] = (sources, table)
    return rules


def transition(state, rules):
    output = [0] * N
    for target, (sources, table) in rules.items():
        output[target] = eval_table([state[j] for j in sources], table)
    return tuple(output)


def observe(bit, rng):
    if rng.random() < MISSING:
        return None
    if rng.random() < NOISE:
        return 1 - bit
    return bit


def run_condition(rules, allow_drift, seed):
    rng = random.Random(seed)
    effects = {(s, t): [0, 0]
               for s in range(N_OBS) for t in range(N_OBS)}
    sham = {t: [0, 0] for t in range(N_OBS)}

    for _ in range(PAIRS):
        base = tuple(rng.randrange(2) for _ in range(N))
        baseline = transition(base, rules)

        # Sham replicate: no intended observed intervention.
        sham_state = list(base)
        if allow_drift:
            for h in range(N_OBS, N):
                if rng.random() < DRIFT_PROB:
                    sham_state[h] ^= 1
        sham_output = transition(tuple(sham_state), rules)

        for target in range(N_OBS):
            a, b = observe(baseline[target], rng), observe(sham_output[target], rng)
            if a is not None and b is not None:
                sham[target][1] += 1
                sham[target][0] += (a != b)

        # Intervention pairs: flip one observed bit; latent state may drift.
        for source in range(N_OBS):
            altered = list(base)
            altered[source] ^= 1
            if allow_drift:
                for h in range(N_OBS, N):
                    if rng.random() < DRIFT_PROB:
                        altered[h] ^= 1
            outcome = transition(tuple(altered), rules)
            for target in range(N_OBS):
                a, b = observe(baseline[target], rng), observe(outcome[target], rng)
                if a is not None and b is not None:
                    effects[source, target][1] += 1
                    effects[source, target][0] += (a != b)

    sham_rates = {
        t: (sham[t][0] / sham[t][1] if sham[t][1] else 0.0)
        for t in range(N_OBS)
    }
    inferred = set()
    effect_rates = {}
    thresholds = {}
    for pair, (changed, total) in effects.items():
        rate = changed / total if total else 0.0
        effect_rates[pair] = rate
        threshold = max(0.08, sham_rates[pair[1]] + 0.08)
        thresholds[pair] = threshold
        if rate > threshold:
            inferred.add(pair)

    true_edges = {
        (source, target)
        for target in range(N_OBS)
        for source in rules[target][0]
        if source < N_OBS
    }
    tp = len(inferred & true_edges)
    fp = len(inferred - true_edges)
    fn = len(true_edges - inferred)
    precision = tp / (tp + fp) if tp + fp else 1.0
    recall = tp / (tp + fn) if tp + fn else 1.0
    return {
        "true_edges": len(true_edges),
        "inferred_edges": len(inferred),
        "true_positive": tp,
        "false_positive": fp,
        "false_negative": fn,
        "precision": precision,
        "recall": recall,
        "exact_graph": inferred == true_edges,
        "mean_sham_instability": statistics.mean(sham_rates.values()),
        "mean_intervention_change_rate": statistics.mean(effect_rates.values()),
        "sham_rates_by_target": sham_rates,
        "thresholds_by_target": {str(k): v for k, v in thresholds.items()},
    }


def main():
    results = []
    for epoch in range(EPOCHS):
        rules = make_system(SEED + epoch)
        stable = run_condition(rules, False, SEED + 100 + epoch)
        drift = run_condition(rules, True, SEED + 200 + epoch)
        results.append({"epoch": epoch, "stable_context": stable,
                        "hidden_context_drift": drift})

    print(json.dumps({
        "protocol": {
            "observed_nodes": N_OBS,
            "latent_nodes": N_HIDDEN,
            "epochs": EPOCHS,
            "paired_trials_per_epoch": PAIRS,
            "hidden_bit_drift_probability": DRIFT_PROB,
            "measurement_noise": NOISE,
            "missing_measurements": MISSING,
            "mechanisms": "random Boolean truth tables, 1-3 inputs",
            "detector": "sham disagreement rate + 0.08; minimum threshold 0.08",
            "seeds": "fixed deterministic seeds",
        },
        "results": results,
    }, indent=2))


if __name__ == "__main__":
    main()
