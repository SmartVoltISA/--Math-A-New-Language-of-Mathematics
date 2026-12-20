import numpy as np
import pandas as pd

N = 8
TRIALS = 500
T = 250
A_DECAY = 0.45
MEMORY_RHO = 0.92
MEMORY_GAIN = 0.18


def relation_matrix(rng, n=N):
    scale = rng.uniform(0.05, 0.45)
    a = rng.normal(size=(n, n))
    a = (a + a.T) / 2
    np.fill_diagonal(a, 0)
    radius = max(abs(np.linalg.eigvals(a)))
    return a * (scale / radius), scale


def run(seed, regime, memory=True, relations=True, restorative=True):
    rng = np.random.default_rng(seed)
    w, scale = relation_matrix(rng)
    if not relations:
        w = np.zeros_like(w)

    if regime == "outward":
        k_in, k_out, internal_source = 0.0, 0.30, np.full(N, 0.45)
    elif regime == "inward":
        k_in, k_out, internal_source = 0.30, 0.02, np.zeros(N)
    elif regime == "bidirectional":
        k_in, k_out, internal_source = 0.22, 0.22, np.zeros(N)
    else:
        raise ValueError(regime)

    external = np.full(N, 0.45)
    g = MEMORY_GAIN if memory else 0.0
    a_mat = (1 - A_DECAY - k_out) * np.eye(N) + w
    c = internal_source + k_in * external

    if restorative:
        top_left = a_mat - g * np.eye(N)
        top_right = g * np.eye(N)
    else:
        top_left = a_mat
        top_right = g * np.eye(N)

    transition = np.block([
        [top_left, top_right],
        [(1 - MEMORY_RHO) * np.eye(N), MEMORY_RHO * np.eye(N)],
    ])
    spectral_radius = float(max(abs(np.linalg.eigvals(transition))))
    stable = spectral_radius < 1 - 1e-10

    if not stable:
        return dict(seed=seed, regime=regime, memory=memory, relations=relations,
                    restorative=restorative, scale=scale, spectral_radius=spectral_radius,
                    stable=False, settle=None, final_error=np.nan,
                    gross_flow=np.nan, net_flow=np.nan)

    equilibrium_matrix = np.eye(N) - a_mat if restorative else np.eye(N) - a_mat - g * np.eye(N)
    target = np.linalg.solve(equilibrium_matrix, c)
    x = target.copy()
    m = target.copy()
    x[0] += 0.8
    errors = []
    for _ in range(T):
        if restorative:
            x_next = a_mat @ x + g * (m - x) + c
        else:
            x_next = a_mat @ x + g * m + c
        m_next = MEMORY_RHO * m + (1 - MEMORY_RHO) * x
        x, m = x_next, m_next
        errors.append(float(np.linalg.norm(x - target) / np.sqrt(N)))

    errors = np.asarray(errors)
    threshold = max(1e-5, 0.05 * errors[0])
    settle = next((i + 1 for i in range(len(errors))
                   if np.all(errors[i:] < threshold)), None)
    j_in = k_in * external
    j_out = k_out * target
    return dict(seed=seed, regime=regime, memory=memory, relations=relations,
                restorative=restorative, scale=scale, spectral_radius=spectral_radius,
                stable=True, settle=settle, final_error=float(errors[-1]),
                gross_flow=float(np.mean(j_in + j_out)),
                net_flow=float(np.mean(j_in - j_out)))


def main():
    rows = []
    for restorative in (True, False):
        for regime in ("outward", "inward", "bidirectional"):
            for memory in (False, True):
                for relations in (False, True):
                    for i in range(TRIALS):
                        rows.append(run(20000 + i, regime, memory, relations, restorative))
    df = pd.DataFrame(rows)
    for label, subset in (("restorative_memory", df[df.restorative]),
                          ("positive_reinforcement", df[~df.restorative])):
        print("\\n", label)
        summary = subset.groupby(["regime", "memory", "relations"]).agg(
            stable_rate=("stable", "mean"),
            median_settle=("settle", "median"),
            p90_settle=("settle", lambda x: x.quantile(.90)),
            mean_gross_flow=("gross_flow", "mean"),
            mean_net_flow=("net_flow", "mean"),
        ).round(4)
        print(summary.to_string())
    df.to_csv("omega_boundary_exchange_021_results.csv", index=False)
    print("\\nTOTAL_RUNS", len(df))
    print("STABLE_RESTORATIVE", int(df[df.restorative].stable.sum()), "/", int(df.restorative.sum()))
    print("STABLE_POSITIVE", int(df[~df.restorative].stable.sum()), "/", int((~df.restorative).sum()))


if __name__ == "__main__":
    main()
