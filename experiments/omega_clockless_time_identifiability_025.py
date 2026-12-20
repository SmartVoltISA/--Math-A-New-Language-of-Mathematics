"""Ω-025: Clockless time identifiability test.

Synthetic test: identical ordered state paths are assigned different external
durations. State-only, path-length, and memory-trace measures are computed
without supplying timestamps to the system.

This is a structural identifiability test, not a physical-time model.
"""
import numpy as np

def path(u):
    u = np.asarray(u)
    return np.stack([
        np.sin(2*np.pi*u),
        np.cos(2*np.pi*u),
        0.35*np.sin(6*np.pi*u)
    ], axis=-1)

def measures(seq, rho=0.94):
    delta = np.diff(seq, axis=0)
    path_length = np.linalg.norm(delta, axis=1).sum()
    memory = np.zeros(seq.shape[1])
    memory_innovation = 0.0
    for state in seq:
        updated = rho * memory + (1-rho) * state
        memory_innovation += np.linalg.norm(updated-memory)
        memory = updated
    return {
        "path_length": float(path_length),
        "memory_innovation": float(memory_innovation),
        "observed_transitions": int(len(seq)-1),
        "mean_change_per_observation": float(path_length/(len(seq)-1))
    }

def main():
    states = path(np.linspace(0, 1, 501))
    rows = []
    for speed, duration in [(0.5, 2.0), (1.0, 1.0), (2.0, 0.5)]:
        rows.append({"case": f"same_path_speed_{speed:g}",
                     "external_duration_not_given_to_system": duration,
                     **measures(states)})
    midpoint = len(states)//2
    paused = np.concatenate([
        states[:midpoint+1],
        np.repeat(states[midpoint:midpoint+1], 200, axis=0),
        states[midpoint+1:]
    ])
    rows.append({"case": "same_path_plus_200_repeated_states",
                 "external_duration_not_given_to_system": 2.0,
                 **measures(paused)})
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
