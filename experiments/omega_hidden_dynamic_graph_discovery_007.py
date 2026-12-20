#!/usr/bin/env python3
"""Ω Hidden Dynamic Graph Discovery 007.

Learns a nonuniform directed interaction graph from binary transition
observations only. No spatial range or change timestamps are supplied.
The candidate family assumes sparse in-degree <= 2 and parity/XOR updates.
Measurements have independent bit-flip noise and missing values.
Standard-library only; deterministic seeds.
"""
import itertools
import random
import statistics

N = 10
TOTAL_TRANSITIONS = 600
EPOCH_LENGTH = 200
NOISE_RATE = 0.01
MISSING_RATE = 0.08
MAX_IN_DEGREE = 2
WINDOW = 100
SEED = 74021


def make_graph(seed):
    rng = random.Random(seed)
    edges = set()
    for target in range(N):
        candidates = [j for j in range(N) if j != target]
        rng.shuffle(candidates)
        degree = rng.choice((1, 2, 2))
        for source in candidates[:degree]:
            edges.add((target, source))
    return edges


def make_data():
    graphs = [make_graph(100 + k) for k in range(3)]
    rng = random.Random(SEED)
    clean_x, clean_y = [], []
    for t in range(TOTAL_TRANSITIONS):
        x = [rng.randrange(2) for _ in range(N)]
        graph = graphs[t // EPOCH_LENGTH]
        y = []
        for target in range(N):
            parity = sum(x[source] for node, source in graph
                         if node == target) % 2
            y.append(x[target] ^ parity)
        clean_x.append(x)
        clean_y.append(y)

    observed_x, observed_y = [], []
    for t in range(TOTAL_TRANSITIONS):
        rr = random.Random(SEED + 200000 + t)
        ox, oy = [], []
        for bit in clean_x[t]:
            if rr.random() < MISSING_RATE:
                ox.append(None)
            elif rr.random() < NOISE_RATE:
                ox.append(1 - bit)
            else:
                ox.append(bit)
        for bit in clean_y[t]:
            if rr.random() < MISSING_RATE:
                oy.append(None)
            elif rr.random() < NOISE_RATE:
                oy.append(1 - bit)
            else:
                oy.append(bit)
        observed_x.append(ox)
        observed_y.append(oy)
    return graphs, clean_x, clean_y, observed_x, observed_y


def fit_graph(start, end, observed_x, observed_y):
    """Infer each target's incoming sources from a window; all nodes compete."""
    inferred = {}
    for target in range(N):
        candidates = [j for j in range(N) if j != target]
        subsets = [()] + [(j,) for j in candidates]
        subsets += list(itertools.combinations(candidates, MAX_IN_DEGREE))
        rows = []
        for t in range(start, end):
            if observed_x[t][target] is None or observed_y[t][target] is None:
                continue
            delta = observed_x[t][target] ^ observed_y[t][target]
            rows.append((observed_x[t], delta))
        rng = random.Random(4321 + start * 7 + target)
        rng.shuffle(rows)
        split = int(0.7 * len(rows))
        validation = rows[split:]

        best = None
        for subset in subsets:
            usable = [(x, y) for x, y in validation
                      if all(x[j] is not None for j in subset)]
            if len(usable) < 8:
                continue
            score = sum((sum(x[j] for j in subset) % 2) == y
                        for x, y in usable) / len(usable)
            key = (score, -len(subset))
            if best is None or key > best[0]:
                best = (key, subset)
        inferred[target] = set(best[1]) if best else set()
    return inferred


def edge_set(per_target):
    return {(target, source) for target, sources in per_target.items()
            for source in sources}


def score_graph(per_target, start, end, clean_x, clean_y):
    correct = total = 0
    for t in range(start, end):
        x, y = clean_x[t], clean_y[t]
        for target in range(N):
            pred = x[target] ^ (
                sum(x[source] for source in per_target[target]) % 2)
            correct += pred == y[target]
            total += 1
    return correct / total


def main():
    graphs, clean_x, clean_y, ox, oy = make_data()
    windows = []
    for start in range(0, TOTAL_TRANSITIONS, WINDOW):
        end = min(TOTAL_TRANSITIONS, start + WINDOW)
        model = fit_graph(start, end, ox, oy)
        windows.append((start, end, model, edge_set(model)))

    print("nodes", N)
    print("transitions", TOTAL_TRANSITIONS)
    print("noise_rate", NOISE_RATE, "missing_rate", MISSING_RATE)
    print("candidate_topology", "all ordered non-self pairs; no spatial range")
    print("assumed_model_class", "parity/XOR update; maximum in-degree 2")
    print("window_size", WINDOW)
    print("windows")
    for start, end, model, inferred in windows:
        true = graphs[start // EPOCH_LENGTH]
        tp = len(inferred & true)
        fp = len(inferred - true)
        fn = len(true - inferred)
        precision = tp / (tp + fp) if tp + fp else 1.0
        recall = tp / (tp + fn) if tp + fn else 1.0
        print(start, end,
              "true_edges", len(true),
              "inferred_edges", len(inferred),
              "precision", precision,
              "recall", recall,
              "exact_graph", inferred == true)

    print("heldout_prediction_by_epoch")
    epoch_scores = []
    intervention_scores = []
    for epoch in range(3):
        start = epoch * EPOCH_LENGTH
        model = fit_graph(start, start + WINDOW, ox, oy)
        score = score_graph(model, start + WINDOW,
                            start + EPOCH_LENGTH, clean_x, clean_y)
        epoch_scores.append(score)

        correct = total = 0
        for t in range(start + WINDOW, start + EPOCH_LENGTH):
            for flip in range(N):
                x = clean_x[t][:]
                x[flip] ^= 1
                for target in range(N):
                    pred = x[target] ^ (
                        sum(x[source] for source in model[target]) % 2)
                    true = x[target] ^ (
                        sum(x[source] for node, source in graphs[epoch]
                            if node == target) % 2)
                    correct += pred == true
                    total += 1
        intervention_scores.append(correct / total)

    print("heldout_accuracy_by_epoch", epoch_scores)
    print("heldout_accuracy_mean", statistics.mean(epoch_scores))
    print("intervention_prediction_accuracy_by_epoch", intervention_scores)
    print("intervention_prediction_accuracy_mean",
          statistics.mean(intervention_scores))

    print("window_graph_symmetric_differences")
    for k in range(1, len(windows)):
        diff = len(windows[k - 1][3] ^ windows[k][3])
        print(windows[k][0], diff)
    print("true_graph_changes_at", [EPOCH_LENGTH, 2 * EPOCH_LENGTH])
    print("true_graph_change_sizes",
          [len(graphs[0] ^ graphs[1]), len(graphs[1] ^ graphs[2])])


if __name__ == "__main__":
    main()
