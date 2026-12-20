"""Ω-026: Relative temporal rate from two endogenous processes.

The estimator receives only ordered phase observations from A and B.
It receives no timestamp or external clock value. A common observer's
observation windows are used to compare relative phase advance; therefore
this tests relative rate, not absolute duration or clockless physical time.
"""
import numpy as np

SEED = 7
N_OBSERVATIONS = 12000
BLOCK_SIZE = 500
BASE_RATES = {"A": 1.0, "B": 1.8}
B_PAUSE = (4000, 6000)
NOISE_SD = 0.08
PAUSE_THRESHOLD_FRACTION = 0.30

def generate_observations():
    rng = np.random.default_rng(SEED)
    phase_unwrapped = {"A": 0.0, "B": 0.0}
    observed = {"A": [], "B": []}
    for k in range(N_OBSERVATIONS):
        for name in ("A", "B"):
            rate = BASE_RATES[name]
            if name == "B" and B_PAUSE[0] <= k < B_PAUSE[1]:
                rate = 0.0
            increment = max(0.0, rate + rng.normal(0.0, NOISE_SD))
            phase_unwrapped[name] += increment
            observed[name].append(phase_unwrapped[name] % (2*np.pi))
    return {name: np.asarray(values) for name, values in observed.items()}

def infer_relative_rates(observed):
    ratios = []
    for start in range(0, N_OBSERVATIONS, BLOCK_SIZE):
        end = min(start + BLOCK_SIZE, N_OBSERVATIONS)
        advances = {}
        for name in ("A", "B"):
            segment = np.unwrap(observed[name][start:end])
            advances[name] = float(segment[-1] - segment[0])
        ratios.append(advances["B"] / advances["A"])
    return np.asarray(ratios)

def main():
    observed = generate_observations()
    ratios = infer_relative_rates(observed)
    baseline = float(np.median(ratios[:8]))
    threshold = baseline * PAUSE_THRESHOLD_FRACTION
    detected_pause_blocks = np.flatnonzero(ratios < threshold).tolist()
    recovery_median = float(np.median(ratios[12:]))
    print(f"baseline_relative_rate_B_over_A={baseline:.6f}")
    print(f"pause_threshold={threshold:.6f}")
    print(f"detected_pause_blocks_zero_based={detected_pause_blocks}")
    print(f"pause_window_observer_indices={B_PAUSE}")
    print(f"recovery_relative_rate_median={recovery_median:.6f}")
    print("all_block_ratios=" + ",".join(f"{x:.6f}" for x in ratios))

if __name__ == "__main__":
    main()
