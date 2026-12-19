#!/usr/bin/env python3
"""Ω Hidden Dynamic Graph Reconstruction from Binary State Histories 006.

The learner never receives graph edges. It reconstructs each node's XOR
neighborhood from observed state transitions, using exhaustive search over
a predeclared candidate neighborhood (circular distance <= 4).
Three hidden graph regimes are fixed across independent trajectories and
change every 30 transitions. Standard-library only.
"""
import random
from statistics import mean

N = 24
T = 90
BLOCK = 30
TRAIN_SEEDS = range(100, 140)
TEST_SEEDS = range(1000, 1020)
INTERVENTION_TIME = 35
CANDIDATE_RADIUS = 4


def make_hidden_graphs():
    rng = random.Random(7331)
    graphs = []
    for _block in range(3):
        graph = [set() for _ in range(N)]
        for i in range(N):
            for j in range(i + 1, N):
                distance = min(j - i, N - (j - i))
                if distance <= CANDIDATE_RADIUS and rng.random() < 0.28:
                    graph[i].add(j)
                    graph[j].add(i)
        graphs.append(graph)
    return graphs


HIDDEN_GRAPHS = make_hidden_graphs()


def simulate(seed, intervention=None):
    rng = random.Random(seed)
    state = [rng.randrange(2) for _ in range(N)]
    states = [state]
    for t in range(T - 1):
        graph = HIDDEN_GRAPHS[min(t // BLOCK, 2)]
        nxt = []
        for i in range(N):
            parity = 0
            for j in graph[i]:
                parity ^= state[j]
            value = state[i] ^ parity
            if intervention and t + 1 == intervention[0] and i == intervention[1]:
                value ^= 1
            nxt.append(value)
        state = nxt
        states.append(state)
    return states


def candidate_neighbors(i):
    return [j for j in range(N) if j != i and
            min((j - i) % N, (i - j) % N) <= CANDIDATE_RADIUS]


def fit_graph(runs, block, shuffle_labels=False, seed=999):
    start = block * BLOCK
    end = min((block + 1) * BLOCK, T - 1)
    directed = []
    node_fit_accuracy = []
    rng = random.Random(seed)

    for i in range(N):
        candidates = candidate_neighbors(i)
        samples = []
        for states in runs:
            for t in range(start, end):
                target = states[t + 1][i] ^ states[t][i]
                values = [states[t][j] for j in candidates]
                samples.append((values, target))

        if shuffle_labels:
            labels = [target for _values, target in samples]
            rng.shuffle(labels)
            samples = [(samples[k][0], labels[k]) for k in range(len(samples))]

        best_mask = 0
        best_correct = -1
        best_complexity = 10**9
        for mask in range(1 << len(candidates)):
            correct = 0
            for values, target in samples:
                prediction = 0
                for k, value in enumerate(values):
                    if (mask >> k) & 1:
                        prediction ^= value
                correct += prediction == target
            complexity = mask.bit_count()
            if (correct > best_correct or
                    (correct == best_correct and complexity < best_complexity)):
                best_mask = mask
                best_correct = correct
                best_complexity = complexity

        directed.append({candidates[k] for k in range(len(candidates))
                         if (best_mask >> k) & 1})
        node_fit_accuracy.append(best_correct / len(samples))

    # An undirected edge is accepted only if both endpoints infer each other.
    graph = [set() for _ in range(N)]
    for i in range(N):
        for j in directed[i]:
            if i in directed[j]:
                graph[i].add(j)
    return graph, node_fit_accuracy


def edges(graph):
    return {(i, j) for i in range(N) for j in graph[i] if i < j}


def graph_scores(predicted, actual):
    p, a = edges(predicted), edges(actual)
    tp = len(p & a)
    fp = len(p - a)
    fn = len(a - p)
    precision = tp / (tp + fp) if tp + fp else 1.0
    recall = tp / (tp + fn) if tp + fn else 1.0
    return {
        "true_edges": len(a), "inferred_edges": len(p),
        "tp": tp, "fp": fp, "fn": fn,
        "precision": precision, "recall": recall,
        "exact": p == a,
    }


def predict_accuracy(runs, inferred_graphs):
    correct = persistence = total = 0
    for block, graph in enumerate(inferred_graphs):
        for states in runs:
            for t in range(block * BLOCK, min((block + 1) * BLOCK, T - 1)):
                for i in range(N):
                    prediction = states[t][i]
                    for j in graph[i]:
                        prediction ^= states[t][j]
                    target = states[t + 1][i]
                    correct += prediction == target
                    persistence += states[t][i] == target
                    total += 1
    return correct / total, persistence / total


def rollout_from(state, start_t, inferred_graphs):
    current = state[:]
    trajectory = [current]
    for t in range(start_t, T - 1):
        graph = inferred_graphs[min(t // BLOCK, 2)]
        nxt = []
        for i in range(N):
            value = current[i]
            for j in graph[i]:
                value ^= current[j]
            nxt.append(value)
        current = nxt
        trajectory.append(current)
    return trajectory


def main():
    train = [simulate(seed) for seed in TRAIN_SEEDS]
    test = [simulate(seed) for seed in TEST_SEEDS]

    fitted = [fit_graph(train, block) for block in range(3)]
    inferred_graphs = [item[0] for item in fitted]

    print("train_trajectories", len(train))
    print("test_trajectories", len(test))
    print("hidden_graph_edge_counts", [len(edges(g)) for g in HIDDEN_GRAPHS])

    exact_count = 0
    for block, graph in enumerate(inferred_graphs):
        score = graph_scores(graph, HIDDEN_GRAPHS[block])
        exact_count += score["exact"]
        print("block", block, "graph_score", score,
              "mean_node_fit_accuracy", mean(fitted[block][1]))

    learned, persistence = predict_accuracy(test, inferred_graphs)
    print("heldout_state_prediction_accuracy", learned)
    print("persistence_baseline_accuracy", persistence)

    shuffled_graphs = [
        fit_graph(train, block, shuffle_labels=True, seed=900 + block)[0]
        for block in range(3)
    ]
    shuffled_accuracy, _ = predict_accuracy(test, shuffled_graphs)
    print("shuffled_label_control_prediction_accuracy", shuffled_accuracy)
    print("exact_graph_regimes_recovered", exact_count, "of 3")

    intervention_errors = []
    intervention_effect_states = []
    for seed in TEST_SEEDS:
        baseline = simulate(seed)
        node = seed % N
        actual = simulate(seed, (INTERVENTION_TIME, node))
        perturbed = baseline[INTERVENTION_TIME][:]
        perturbed[node] ^= 1
        predicted = rollout_from(perturbed, INTERVENTION_TIME, inferred_graphs)
        actual_tail = actual[INTERVENTION_TIME:]
        intervention_errors.extend(
            sum(a != b for a, b in zip(pred, truth))
            for pred, truth in zip(predicted, actual_tail)
        )
        intervention_effect_states.extend(
            sum(a != b for a, b in zip(base, changed))
            for base, changed in zip(baseline[INTERVENTION_TIME:], actual_tail)
        )

    print("intervention_trials", len(TEST_SEEDS))
    print("intervention_rollout_exact_fraction",
          sum(v == 0 for v in intervention_errors) / len(intervention_errors))
    print("intervention_rollout_mean_state_error", mean(intervention_errors))
    print("mean_changed_nodes_after_intervention", mean(intervention_effect_states))

    for block in range(2):
        before = edges(HIDDEN_GRAPHS[block])
        after = edges(HIDDEN_GRAPHS[block + 1])
        print("regime_change", block, "symmetric_edge_difference",
              len(before ^ after), "jaccard",
              len(before & after) / len(before | after))


if __name__ == "__main__":
    main()
