#!/usr/bin/env python3
"""Omega PLEC Graph 005 exploratory structural-memory simulation."""
import argparse, json, random
import networkx as nx
import numpy as np
import pandas as pd
from scipy import stats

ARMS = ["STATIC", "LOCAL_PERSIST", "RANDOM_PERSIST", "LOCAL_DECAY", "RANDOM_DECAY"]

def make_graph(kind, n, seed):
    rng = random.Random(seed)
    if kind == "ER":
        G = nx.gnp_random_graph(n, 6/(n-1), seed=seed)
    elif kind == "SW":
        G = nx.watts_strogatz_graph(n, 6, 0.15, seed=seed)
    else:
        b = n // 4
        pout = 0.015
        pin = (6 - pout*(n-b))/(b-1)
        sizes = [b]*4
        probs = [[pin if i == j else pout for j in range(4)] for i in range(4)]
        G = nx.stochastic_block_model(sizes, probs, seed=seed)
    comps = [list(c) for c in nx.connected_components(G)]
    if len(comps) > 1:
        for a, b in zip(comps[:-1], comps[1:]):
            G.add_edge(rng.choice(a), rng.choice(b))
    return G

def deterministic_recover(G, states, rem):
    new = states.copy()
    rr = rem.copy()
    for i in range(len(states)):
        if states[i] == 0:
            rr[i] -= 1
            if rr[i] <= 0:
                vals = [states[j] for j in G.neighbors(i) if states[j] != 0]
                s = sum(vals)
                new[i] = 1 if s > 0 else (-1 if s < 0 else (1 if i % 2 == 0 else -1))
                rr[i] = 0
    return new, rr

def step_states(G, states, ttl_left, weights, rng, base_p=0.28, gamma=0.9):
    new = states.copy()
    rem = ttl_left.copy()
    for i, x in enumerate(states):
        if x == 0:
            rem[i] -= 1
            if rem[i] <= 0:
                vals = [states[j] for j in G.neighbors(i) if states[j] != 0]
                z = sum(vals)
                new[i] = 1 if z > 0 else (-1 if z < 0 else rng.choice((-1, 1)))
                rem[i] = 0
    candidates, probs = [], []
    for i in range(len(states)):
        if new[i] == 0:
            continue
        vals = [new[j] for j in G.neighbors(i) if new[j] != 0]
        if not vals or 1 not in vals or -1 not in vals:
            continue
        if abs(sum(vals))/len(vals) > 0.5:
            continue
        inc = [weights[tuple(sorted((i, j)))] for j in G.neighbors(i)]
        mem = max(0.0, sum(inc)/len(inc)-1.0) if inc else 0.0
        p = min(0.8, base_p*(1 + gamma*min(2.0, mem)))
        candidates.append(i)
        probs.append(p)
    born = []
    for i, p in zip(candidates, probs):
        if rng.random() < p:
            born.append(i)
            new[i] = 0
            rem[i] = 3
    return new, rem, born

def build_train_schedule(G, seed, init):
    rng = random.Random(seed)
    states = init.copy()
    rem = [0]*len(states)
    sched = []
    for _ in range(40):
        states, rem = deterministic_recover(G, states, rem)
        candidates = []
        for i in range(len(states)):
            if states[i] == 0:
                continue
            vals = [states[j] for j in G.neighbors(i) if states[j] != 0]
            if vals and 1 in vals and -1 in vals and abs(sum(vals))/len(vals) <= 0.5:
                candidates.append(i)
        born = [i for i in candidates if rng.random() < 0.28]
        for i in born:
            states[i] = 0
            rem[i] = 3
        sched.append(born)
    return sched

def run_one(G, arm, seed, train_schedule, init_states):
    probe_rng = random.Random(seed)
    edge_rng = random.Random(seed+999999)
    edges = [tuple(sorted(e)) for e in G.edges()]
    weights = {e: 1.0 for e in edges}
    states = init_states.copy()
    rem = [0]*len(states)
    actual_train_births = 0
    actual_updates = 0
    for born in train_schedule:
        states, rem = deterministic_recover(G, states, rem)
        eligible = [i for i in range(len(states)) if states[i] != 0]
        chosen = [i for i in born if i in eligible]
        actual_train_births += len(chosen)
        for i in chosen:
            states[i] = 0
            rem[i] = 3
        upd = set()
        for i in chosen:
            upd.update(tuple(sorted((i, j))) for j in G.neighbors(i))
        actual_updates += len(upd)
        if arm in ("LOCAL_PERSIST", "LOCAL_DECAY"):
            for e in upd:
                weights[e] += 0.2
        elif arm in ("RANDOM_PERSIST", "RANDOM_DECAY"):
            for e in edge_rng.sample(edges, len(upd)):
                weights[e] += 0.2
    states = [1 if probe_rng.random() < 0.5 else -1 for _ in states]
    rem = [0]*len(states)
    if arm.endswith("DECAY"):
        for _ in range(20):
            for e in edges:
                weights[e] = 1.0 + (weights[e]-1.0)*0.90
    occ, lcc, births = [], [], []
    for _ in range(40):
        if arm.endswith("DECAY"):
            for e in edges:
                weights[e] = 1.0 + (weights[e]-1.0)*0.98
        states, rem, born = step_states(G, states, rem, weights, probe_rng)
        births.append(len(born))
        zeros = {i for i, x in enumerate(states) if x == 0}
        occ.append(len(zeros)/len(states))
        best = max((len(c) for c in nx.connected_components(G.subgraph(zeros))), default=0) if zeros else 0
        lcc.append(best/len(states))
    return {
        "probe_births": sum(births),
        "mean_occupancy": float(np.mean(occ)),
        "mean_lcc": float(np.mean(lcc)),
        "final_lcc": float(lcc[-1]),
        "edge_memory_excess": float(np.mean([w-1 for w in weights.values()])),
        "max_edge_weight": float(max(weights.values())),
        "training_births_actual": actual_train_births,
        "training_edge_updates_actual": actual_updates
    }

def paired(df, a, b, metric, topo=None):
    da = df[df.arm == a].copy()
    db = df[df.arm == b].copy()
    if topo is not None:
        da = da[da.topology == topo]
        db = db[db.topology == topo]
    m = da.merge(db, on=["topology", "n", "seed"], suffixes=("_a", "_b"))
    d = (m[metric+"_a"] - m[metric+"_b"]).to_numpy()
    mean = float(np.mean(d))
    se = float(np.std(d, ddof=1)/np.sqrt(len(d)))
    crit = float(stats.t.ppf(0.975, len(d)-1))
    return {"n_pairs": len(d), "mean_difference": mean, "ci95_low": mean-crit*se,
            "ci95_high": mean+crit*se, "positive_pairs": int(np.sum(d>0)),
            "negative_pairs": int(np.sum(d<0)), "ties": int(np.sum(d==0))}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", default="omega_plec_graph_005_raw.csv")
    ap.add_argument("--summary", default="omega_plec_graph_005_summary.json")
    args = ap.parse_args()
    rows = []
    for topo in ["ER", "SW", "MOD"]:
        for n in [64, 128]:
            for seed in range(30):
                gs = 100000 + seed + n*100 + {"ER":1, "SW":2, "MOD":3}[topo]*1000000
                G = make_graph(topo, n, gs)
                ir = random.Random(200000 + seed + n*100 + {"ER":1, "SW":2, "MOD":3}[topo]*1000000)
                init = [1 if ir.random() < 0.5 else -1 for _ in range(n)]
                sched = build_train_schedule(G, 300000+seed+n*100, init)
                for ai, arm in enumerate(ARMS):
                    r = run_one(G, arm, 400000+seed+n*100+ai*100000, sched, init)
                    rows.append({"topology":topo, "n":n, "seed":seed, "arm":arm,
                                 "mean_degree":2*G.number_of_edges()/n,
                                 "training_births_schedule":sum(map(len,sched)), **r})
    df = pd.DataFrame(rows)
    metrics = ["mean_lcc", "final_lcc", "probe_births", "mean_occupancy"]
    comparisons = {}
    pairs = [("LOCAL_PERSIST","RANDOM_PERSIST"),("LOCAL_DECAY","RANDOM_DECAY"),
             ("LOCAL_PERSIST","STATIC"),("RANDOM_PERSIST","STATIC"),
             ("LOCAL_DECAY","STATIC"),("RANDOM_DECAY","STATIC")]
    for a, b in pairs:
        comparisons[f"{a}_minus_{b}"] = {m:paired(df,a,b,m) for m in metrics}
    by_topo = {}
    for topo in ["ER","SW","MOD"]:
        by_topo[topo] = {}
        for a,b in pairs[:2]:
            by_topo[topo][f"{a}_minus_{b}"] = {m:paired(df,a,b,m,topo) for m in metrics}
    arm_means = {}
    for arm in ARMS:
        s = df[df.arm == arm]
        arm_means[arm] = {m:float(s[m].mean()) for m in
                          ["mean_lcc","final_lcc","probe_births","mean_occupancy","edge_memory_excess"]}
    piv = df.pivot_table(index=["topology","n","seed"], columns="arm", values="training_births_actual")
    births_equal = bool((piv.nunique(axis=1) == 1).all())
    upd = df.pivot_table(index=["topology","n","seed"], columns="arm", values="training_edge_updates_actual")
    updates_equal = bool(((upd["LOCAL_PERSIST"] == upd["RANDOM_PERSIST"]) &
                          (upd["LOCAL_DECAY"] == upd["RANDOM_DECAY"])).all())
    mass_equal = bool(abs(df[df.arm=="LOCAL_PERSIST"].edge_memory_excess.mean() -
                     df[df.arm=="RANDOM_PERSIST"].edge_memory_excess.mean()) < 1e-12)
    summary = {
      "experiment":"OMEGA_PLEC_GRAPH_005",
      "status":"completed exploratory simulation; not preregistered",
      "design":{"topologies":["ER","SW","MOD"],"sizes":[64,128],"seeds_per_topology_size":30,
        "base_graphs":180,"arms":ARMS,"arm_runs":len(df),"training_steps":40,"washout_steps":20,
        "probe_steps":40,"ttl":3,"base_birth_probability":0.28,"edge_reinforcement_increment":0.2,
        "decay_washout_factor":0.90,"decay_probe_factor":0.98,"reinforcement_cap":"none",
        "primary_metric":"mean_lcc during 40-step probe phase"},
      "validation":{"all_900_runs_present":len(df)==900,"training_birth_counts_equal_across_arms":births_equal,
        "local_vs_random_edge_update_counts_equal":updates_equal,
        "local_vs_random_total_reinforcement_mass_equal":mass_equal,
        "mean_degree_by_topology_size":{f"{t}_{n}":float(df[(df.topology==t)&(df.n==n)].mean_degree.mean())
                                        for t in ["ER","SW","MOD"] for n in [64,128]}},
      "arm_means":arm_means,"primary_comparisons":comparisons,"topology_subgroups":by_topo}
    df.to_csv(args.csv, index=False)
    with open(args.summary, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(json.dumps(summary["validation"], ensure_ascii=False, indent=2))
    print(json.dumps(comparisons["LOCAL_PERSIST_minus_RANDOM_PERSIST"], ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
