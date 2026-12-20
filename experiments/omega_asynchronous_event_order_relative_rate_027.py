"""Ω-027: Asynchronous event-order relative-rate test.

The estimator receives only an ordered stream of event labels ('A' or 'B').
It receives no timestamps and no shared step counter. A-events provide an
endogenous event reference: count B events between consecutive A events.

Important: the simulator uses hidden continuous time to generate the event
stream and schedule B's pause. This is a generative ground truth, not an
input to the estimator.
"""
import numpy as np

def generate(seed, duration=10000.0, rate_a=1.0, rate_b=1.8,
             pause_start=4000.0, pause_end=6000.0):
    rng = np.random.default_rng(seed)
    t = 0.0
    events = []
    while t < duration:
        wait_a = rng.exponential(1.0 / rate_a)
        wait_b = (np.inf if pause_start <= t < pause_end
                  else rng.exponential(1.0 / rate_b))
        next_a, next_b = t + wait_a, t + wait_b
        if next_a <= next_b and next_a <= duration:
            t = next_a
            events.append("A")
        elif next_b <= duration:
            t = next_b
            events.append("B")
        else:
            break
    return events

def estimate_from_labels(labels, block_intervals=250):
    # Only labels are used here. No timestamps or global clock.
    counts, b_count = [], 0
    for label in labels:
        if label == "B":
            b_count += 1
        elif label == "A":
            counts.append(b_count)
            b_count = 0
    estimates = []
    for i in range(0, len(counts) - block_intervals + 1, block_intervals):
        block = counts[i:i + block_intervals]
        estimates.append(float(np.mean(block)))
    return np.asarray(estimates), np.asarray(counts)

def main():
    all_estimates = []
    event_totals = []
    for seed in range(20):
        labels = generate(seed)
        estimates, counts = estimate_from_labels(labels)
        all_estimates.append(estimates)
        event_totals.append(len(labels))
    # With A rate=1, pause begins near A-interval 4000 and ends near 6000.
    # 250-interval bins therefore place pause approximately in bins 16..23.
    pre = np.mean([np.mean(x[:16]) for x in all_estimates])
    pause = np.mean([np.mean(x[16:24]) for x in all_estimates])
    post = np.mean([np.mean(x[24:]) for x in all_estimates])
    print("seeds=20")
    print("mean_B_events_per_A_interval_pre_pause=", round(float(pre), 6))
    print("mean_B_events_per_A_interval_during_pause=", round(float(pause), 6))
    print("mean_B_events_per_A_interval_post_pause=", round(float(post), 6))
    print("mean_total_events=", round(float(np.mean(event_totals)), 2))

if __name__ == "__main__":
    main()
