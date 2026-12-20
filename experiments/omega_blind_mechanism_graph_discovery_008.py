#!/usr/bin/env python3
"""Ω-008: blind mechanism-family and hidden-graph discovery.

Synthetic benchmark. Learner is not told the operation or source nodes.
Candidate family is explicitly limited to XOR3, AND3, OR3, MAJ3 over
three inputs. Inputs are actively randomized; observations are noisy/missing.
Standard library only; deterministic seeds.
"""
import itertools
import json
import random
import statistics

N, TOTAL, EPOCH, WINDOW = 10, 600, 200, 100
NOISE, MISSING, SEED = 0.01, 0.08, 88031
OPS = ("XOR3", "AND3", "OR3", "MAJ3")
CANDIDATES = list(itertools.combinations(range(N), 3))


def apply_op(op, bits):
    s = sum(bits)
    return {"XOR3": s % 2, "AND3": int(s == 3),
            "OR3": int(s >= 1), "MAJ3": int(s >= 2)}[op]


def make_regime(seed):
    r = random.Random(seed)
    graph, ops = {}, {}
    for target in range(N):
        src = [j for j in range(N) if j != target]
        r.shuffle(src)
        graph[target] = tuple(sorted(src[:3]))
        ops[target] = r.choice(OPS)
    return graph, ops


def generate():
    regimes = [make_regime(500 + k) for k in range(3)]
    rng = random.Random(SEED)
    X, Y = [], []
    for t in range(TOTAL):
        x = [rng.randrange(2) for _ in range(N)]
        graph, ops = regimes[t // EPOCH]
        y = [apply_op(ops[i], [x[j] for j in graph[i]]) for i in range(N)]
        X.append(x)
        Y.append(y)
    OX, OY = [], []
    for t in range(TOTAL):
        r = random.Random(SEED + 100000 + t)
        ox, oy = [], []
        for bit in X[t]:
            if r.random() < MISSING:
                ox.append(None)
            elif r.random() < NOISE:
                ox.append(1 - bit)
            else:
                ox.append(bit)
        for bit in Y[t]:
            if r.random() < MISSING:
                oy.append(None)
            elif r.random() < NOISE:
                oy.append(1 - bit)
            else:
                oy.append(bit)
        OX.append(ox)
        OY.append(oy)
    return regimes, X, Y, OX, OY


def infer_window(start, end, OX, OY, shuffle_pairing=False):
    inferred = {}
    for target in range(N):
        rows = [(OX[t], OY[t][target]) for t in range(start, end)
                if OY[t][target] is not None]
        if shuffle_pairing:
            labels = [y for _, y in rows]
            random.Random(123456 + start * 17 + target).shuffle(labels)
            rows = [(rows[k][0], labels[k]) for k in range(len(rows))]
        rng = random.Random(9000 + start * 13 + target)
        rng.shuffle(rows)
        split = int(0.7 * len(rows))
        train, validation = rows[:split], rows[split:]
        best = None
        for src in CANDIDATES:
            usable = [(x, y) for x, y in train
                      if all(x[j] is not None for j in src)]
            if len(usable) < 20:
                continue
            for op in OPS:
                score = sum(apply_op(op, [x[j] for j in src]) == y
                            for x, y in usable) / len(usable)
                key = (score, -len(src), op)
                if best is None or key > best[0]:
                    best = (key, src, op)
        if best is None:
            inferred[target] = ((), None, 0)
        else:
            usable_val = sum(all(x[j] is not None for j in best[1])
                             for x, _ in validation)
            inferred[target] = (tuple(best[1]), best[2], usable_val)
    return inferred


def predict_score(model, start, end, X, Y, regimes, epoch, intervention=False):
    correct = total = 0
    graph, ops = regimes[epoch]
    for t in range(start, end):
        for i in range(N):
            src, op, _ = model[i]
            if op is None:
                continue
            if not intervention:
                pred = apply_op(op, [X[t][j] for j in src])
                correct += pred == Y[t][i]
                total += 1
            else:
                for flip in range(N):
                    xx = X[t][:]
                    xx[flip] ^= 1
                    pred = apply_op(op, [xx[j] for j in src])
                    truth = apply_op(ops[i], [xx[j] for j in graph[i]])
                    correct += pred == truth
                    total += 1
    return correct / total if total else 0.0


def main():
    regimes, X, Y, OX, OY = generate()
    window_rows = []
    signatures = []
    for start in range(0, TOTAL, WINDOW):
        epoch = start // EPOCH
        model = infer_window(start, start + WINDOW, OX, OY)
        true_graph, true_ops = regimes[epoch]
        graph_exact = sum(tuple(sorted(model[i][0])) == true_graph[i]
                          for i in range(N))
        mechanism_exact = sum(model[i][1] == true_ops[i] for i in range(N))
        joint_exact = sum(tuple(sorted(model[i][0])) == true_graph[i]
                          and model[i][1] == true_ops[i] for i in range(N))
        window_rows.append({"window": f"{start}-{start+WINDOW-1}",
                            "exact_graph_nodes": graph_exact,
                            "exact_mechanisms": mechanism_exact,
                            "joint_exact_nodes": joint_exact})
        signatures.append({(i, tuple(sorted(model[i][0])), model[i][1])
                           for i in range(N)})

    heldout, interventions, negative = [], [], []
    for epoch in range(3):
        start = epoch * EPOCH
        model = infer_window(start, start + WINDOW, OX, OY)
        heldout.append(predict_score(model, start + WINDOW, start + EPOCH,
                                     X, Y, regimes, epoch))
        interventions.append(predict_score(model, start + WINDOW,
                                            start + EPOCH, X, Y, regimes,
                                            epoch, intervention=True))
        shuffled = infer_window(start, start + WINDOW, OX, OY,
                                 shuffle_pairing=True)
        negative.append(predict_score(shuffled, start + WINDOW,
                                       start + EPOCH, X, Y, regimes, epoch))

    inferred_changes = [len(signatures[k-1] ^ signatures[k])
                        for k in range(1, len(signatures))]
    true_changes = []
    for k in (1, 2):
        g0, o0 = regimes[k-1]
        g1, o1 = regimes[k]
        s0 = {(i, g0[i], o0[i]) for i in range(N)}
        s1 = {(i, g1[i], o1[i]) for i in range(N)}
        true_changes.append(len(s0 ^ s1))

    result = {
        "protocol": {"nodes": N, "transitions": TOTAL, "regimes": 3,
                     "window": WINDOW, "noise": NOISE, "missing": MISSING,
                     "candidate_functions": list(OPS),
                     "candidate_sources": "all 3-node subsets of the other 9",
                     "input_design": "independently randomized active probing",
                     "selection": "training 70%; validation 30%; held-out next half"},
        "windows": window_rows,
        "heldout_accuracy": heldout,
        "heldout_mean": statistics.mean(heldout),
        "intervention_accuracy": interventions,
        "intervention_mean": statistics.mean(interventions),
        "shuffled_pairing_negative_control": negative,
        "negative_control_mean": statistics.mean(negative),
        "inferred_adjacent_signature_differences": inferred_changes,
        "true_regime_signature_differences": true_changes
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
