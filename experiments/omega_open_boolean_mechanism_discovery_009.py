#!/usr/bin/env python3
"""Ω-009: open Boolean mechanism discovery with latent inputs.

The learner receives eight observed binary channels. The synthetic generator
contains two additional unobserved channels. No named Boolean operators are
provided: each target uses an arbitrary truth table with 1-3 inputs.
Standard library only; deterministic seeds.
"""
import itertools
import json
import random
import statistics

OBSERVED_N = 8
LATENT_N = 2
TOTAL_N = OBSERVED_N + LATENT_N
EPOCHS = 3
EPOCH_LEN = 600
MAX_ARITY = 3
NOISE = 0.01
MISSING = 0.08
SEED = 99017
ABSTAIN_THRESHOLD = 0.88


def random_rule(rng, arity):
    while True:
        table = rng.randrange(1, 1 << (1 << arity))
        outputs = [(table >> p) & 1 for p in range(1 << arity)]
        if all(any(outputs[p] != outputs[p ^ (1 << j)]
                   for p in range(1 << arity)) for j in range(arity)):
            return table


def eval_rule(table, bits):
    index = sum((bit << i) for i, bit in enumerate(bits))
    return (table >> index) & 1


def make_regime(seed):
    rng = random.Random(seed)
    rules = {}
    for target in range(TOTAL_N):
        candidates = [j for j in range(TOTAL_N) if j != target]
        rng.shuffle(candidates)
        arity = rng.choice([1, 2, 3] if target < OBSERVED_N else [1, 2])
        sources = tuple(sorted(candidates[:arity]))
        rules[target] = (sources, random_rule(rng, arity))
    return rules


def generate():
    regimes = [make_regime(1200 + k) for k in range(EPOCHS)]
    rng = random.Random(SEED)
    clean_x, clean_y = [], []
    for t in range(EPOCHS * EPOCH_LEN):
        x = [rng.randrange(2) for _ in range(TOTAL_N)]
        rules = regimes[t // EPOCH_LEN]
        y = [eval_rule(rules[i][1], [x[j] for j in rules[i][0]])
             for i in range(TOTAL_N)]
        clean_x.append(x)
        clean_y.append(y)

    observed_x, observed_y = [], []
    for t in range(len(clean_x)):
        rr = random.Random(SEED + 500000 + t)
        ox, oy = [], []
        for bit in clean_x[t][:OBSERVED_N]:
            if rr.random() < MISSING:
                ox.append(None)
            elif rr.random() < NOISE:
                ox.append(1 - bit)
            else:
                ox.append(bit)
        for bit in clean_y[t][:OBSERVED_N]:
            if rr.random() < MISSING:
                oy.append(None)
            elif rr.random() < NOISE:
                oy.append(1 - bit)
            else:
                oy.append(bit)
        observed_x.append(ox)
        observed_y.append(oy)
    return regimes, clean_x, clean_y, observed_x, observed_y


def fit_model(rows, target, shuffle_pairs=False):
    clean = [(x, y) for x, y in rows if y is not None]
    random.Random(30000 + target + len(rows)).shuffle(clean)
    if shuffle_pairs:
        labels = [y for _, y in clean]
        random.Random(40000 + target + len(rows)).shuffle(labels)
        clean = [(clean[i][0], labels[i]) for i in range(len(clean))]

    n_train = int(0.60 * len(clean))
    n_val = int(0.80 * len(clean))
    train, validation, test = (clean[:n_train], clean[n_train:n_val],
                               clean[n_val:])
    candidates = []

    for arity in range(MAX_ARITY + 1):
        possible = [j for j in range(OBSERVED_N) if j != target]
        for sources in itertools.combinations(possible, arity):
            counts = [[0, 0] for _ in range(1 << arity)]
            for x, y in train:
                if all(x[j] is not None for j in sources):
                    index = sum(x[j] << k for k, j in enumerate(sources))
                    counts[index][y] += 1
            table = tuple(1 if ones > zeros else 0
                          for zeros, ones in counts)

            def predict(x, src=sources, tab=table):
                if any(x[j] is None for j in src):
                    return None
                index = sum(x[j] << k for k, j in enumerate(src))
                return tab[index]

            usable = [(x, y) for x, y in validation
                      if predict(x) is not None]
            if len(usable) < 30:
                continue
            score = sum(predict(x) == y for x, y in usable) / len(usable)
            candidates.append(((score, -arity), sources, table))

    if not candidates:
        return {"status": "ABSTAIN", "validation": 0.0,
                "test_accuracy": None}

    key, sources, table = max(candidates, key=lambda item: item[0])

    def predict(x):
        if any(x[j] is None for j in sources):
            return None
        index = sum(x[j] << k for k, j in enumerate(sources))
        return table[index]

    usable_test = [(x, y) for x, y in test if predict(x) is not None]
    test_accuracy = (sum(predict(x) == y for x, y in usable_test)
                     / len(usable_test)) if usable_test else None
    return {
        "status": "IDENTIFIED" if key[0] >= ABSTAIN_THRESHOLD else "ABSTAIN",
        "sources": sources, "table": table, "validation": key[0],
        "test_accuracy": test_accuracy, "predict": predict
    }


def main():
    regimes, clean_x, clean_y, observed_x, observed_y = generate()
    epoch_reports = []
    all_test, negative_test, intervention = [], [], []

    for epoch in range(EPOCHS):
        start = epoch * EPOCH_LEN
        nodes = []
        for target in range(OBSERVED_N):
            rows = [(observed_x[t], observed_y[t][target])
                    for t in range(start, start + 360)]
            model = fit_model(rows, target)
            negative = fit_model(rows, target, shuffle_pairs=True)
            nodes.append(model)
            if model["test_accuracy"] is not None:
                all_test.append(model["test_accuracy"])
            if negative["test_accuracy"] is not None:
                negative_test.append(negative["test_accuracy"])

            true_sources, true_table = regimes[epoch][target]
            if (model["status"] == "IDENTIFIED"
                    and all(j < OBSERVED_N for j in true_sources)):
                for t in range(start + 360, start + EPOCH_LEN):
                    for flip in range(OBSERVED_N):
                        x = clean_x[t][:OBSERVED_N]
                        x[flip] ^= 1
                        predicted = model["predict"](x)
                        actual = eval_rule(
                            true_table, [x[j] for j in true_sources])
                        intervention.append(predicted == actual)

        latent_targets = sum(
            any(j >= OBSERVED_N for j in regimes[epoch][i][0])
            for i in range(OBSERVED_N))
        exact = 0
        node_rows = []
        for i, model in enumerate(nodes):
            true_sources, true_table = regimes[epoch][i]
            if (model["status"] == "IDENTIFIED"
                    and all(j < OBSERVED_N for j in true_sources)):
                expected_table = tuple(
                    (true_table >> p) & 1
                    for p in range(1 << len(true_sources)))
                if (tuple(model["sources"]) == tuple(true_sources)
                        and tuple(model["table"]) == expected_table):
                    exact += 1
            node_rows.append({
                "node": i, "status": model["status"],
                "inferred_inputs": list(model.get("sources", ())),
                "validation_accuracy": model["validation"],
                "test_accuracy": model["test_accuracy"]
            })
        epoch_reports.append({
            "epoch": epoch,
            "identified_nodes": sum(m["status"] == "IDENTIFIED"
                                    for m in nodes),
            "true_targets_with_latent_parents": latent_targets,
            "exact_observed_graph_and_truth_table_recoveries": exact,
            "nodes": node_rows
        })

    result = {
        "protocol": {
            "observed_nodes": OBSERVED_N, "latent_nodes_in_generator": LATENT_N,
            "transitions": EPOCHS * EPOCH_LEN, "regimes": EPOCHS,
            "regime_length": EPOCH_LEN,
            "candidate_family": "arbitrary Boolean truth tables, arity 0..3",
            "candidate_inputs": "all subsets of observed non-self channels",
            "noise": NOISE, "missing": MISSING,
            "abstention_threshold": ABSTAIN_THRESHOLD,
            "input_design": "independently randomized active probing"
        },
        "epochs": epoch_reports,
        "mean_heldout_node_accuracy": statistics.mean(all_test),
        "mean_shuffled_pair_negative_control_accuracy":
            statistics.mean(negative_test),
        "counterfactual_accuracy_observed_parent_only":
            sum(intervention) / len(intervention) if intervention else None,
        "counterfactual_cases": len(intervention)
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
