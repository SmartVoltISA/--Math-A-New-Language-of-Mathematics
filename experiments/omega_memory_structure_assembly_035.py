#!/usr/bin/env python3
"""Ω-035: Memory as a structure assembler. Synthetic experiment only."""
import json
import numpy as np

N = 10
P_EDGE = 0.28
NOISE = 0.02
SEEDS = 200
FRACTIONS = (0.10, 0.28, 0.50)


def make_graphs(seed):
    rng = np.random.default_rng(seed)
    iu = np.triu_indices(N, 1)
    A = np.zeros((N, N), dtype=int)
    B = np.zeros((N, N), dtype=int)
    A[iu] = (rng.random(len(iu[0])) < P_EDGE).astype(int)
    B[iu] = (rng.random(len(iu[0])) < P_EDGE).astype(int)
    return A + A.T, B + B.T


def cue(mode):
    return {
        "A": np.array([1., 0., 0., 0.]),
        "B": np.array([0., 1., 0., 0.]),
        "H": np.array([.5, .5, 0., 0.]),
        "falseA_for_B": np.array([.97, .03, 0., 0.]),
    }[mode]


def cosine(a, b):
    den = np.linalg.norm(a) * np.linalg.norm(b)
    return float(np.dot(a, b) / den) if den else 0.0


def trial(seed, mode, obs_fraction, shuffle_memory=False):
    rng = np.random.default_rng(seed + 10000)
    A, B = make_graphs(seed)
    iu = np.triu_indices(N, 1)
    m = len(iu[0])
    Bmem = B.copy()
    if shuffle_memory:
        perm = rng.permutation(m)
        shuffled = np.zeros((N, N), dtype=int)
        shuffled[iu] = B[iu][perm]
        Bmem = shuffled + shuffled.T

    if mode == "A":
        target = A.copy()
    elif mode in ("B", "falseA_for_B"):
        target = B.copy()
    elif mode == "H":
        choose_a = rng.random(m) < .5
        target = np.zeros((N, N), dtype=int)
        target[iu] = np.where(choose_a, A[iu], B[iu])
        target = target + target.T
    else:
        raise ValueError(mode)

    count = max(1, int(round(obs_fraction * m)))
    observed_indices = rng.choice(m, count, replace=False)
    observations = {}
    for z in observed_indices:
        i, j = int(iu[0][z]), int(iu[1][z])
        value = int(target[i, j])
        if rng.random() < NOISE:
            value = 1 - value
        observations[(i, j)] = value

    prior = float(np.mean(list(observations.values())))
    baseline = np.full(m, int(prior >= .5), dtype=int)
    for z, (i, j) in enumerate(zip(*iu)):
        if (i, j) in observations:
            baseline[z] = observations[(i, j)]

    q = cue(mode)
    chosen = A if cosine(q, cue("A")) >= cosine(q, cue("B")) else Bmem
    whole = chosen[iu].copy()
    for z, (i, j) in enumerate(zip(*iu)):
        if (i, j) in observations:
            whole[z] = observations[(i, j)]

    composition = np.zeros(m, dtype=int)
    gated = np.zeros(m, dtype=int)
    abstentions = 0
    for z, (i, j) in enumerate(zip(*iu)):
        if (i, j) in observations:
            composition[z] = gated[z] = observations[(i, j)]
            continue
        local = [((u, v), val) for (u, v), val in observations.items()
                 if u in (i, j) or v in (i, j)]
        scores = []
        for graph in (A, Bmem):
            scores.append(
                sum(int(graph[u, v] == val) for (u, v), val in local) / len(local)
                if local else .5
            )
        if abs(scores[0] - scores[1]) < 1e-12:
            composition[z] = int(prior >= .5)
        else:
            composition[z] = int((A if scores[0] > scores[1] else Bmem)[i, j])

        if (len(local) < 2 or max(scores) < .65
                or abs(scores[0] - scores[1]) < 1e-12):
            gated[z] = int(prior >= .5)
            abstentions += 1
        else:
            gated[z] = int((A if scores[0] > scores[1] else Bmem)[i, j])

    truth = target[iu]
    predictions = {
        "baseline": baseline, "whole": whole,
        "composition": composition, "gated": gated,
    }
    out = {name: float(np.mean(pred == truth))
           for name, pred in predictions.items()}
    out["abstain_unknown_edges"] = abstentions
    return out


def aggregate(mode, fraction, shuffle=False, seed_offset=0):
    rows = [trial(s + seed_offset, mode, fraction, shuffle)
            for s in range(SEEDS)]
    return {
        name: float(np.mean([r[name] for r in rows]))
        for name in ("baseline", "whole", "composition", "gated",
                     "abstain_unknown_edges")
    }


def main():
    result = {"parameters": {
        "nodes": N, "possible_undirected_edges": N * (N - 1) // 2,
        "edge_probability": P_EDGE, "observation_noise": NOISE,
        "seeds_per_condition": SEEDS,
        "observation_fractions": list(FRACTIONS),
    }, "conditions": {}}
    for fraction in FRACTIONS:
        key = str(fraction)
        result["conditions"][key] = {}
        for mode in ("A", "B", "H", "falseA_for_B"):
            result["conditions"][key][mode] = aggregate(
                mode, fraction, seed_offset=1000
            )
    result["negative_control"] = {
        mode: aggregate(mode, .28, shuffle=True, seed_offset=4000)
        for mode in ("H", "falseA_for_B")
    }
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
