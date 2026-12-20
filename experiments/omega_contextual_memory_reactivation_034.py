"""Ω-034: Contextual retrieval, partial return, and false-context control.

Three policies receive identical event streams:
1. current working memory only;
2. episodic retrieval by context-signature similarity;
3. episodic retrieval gated by recent agreement with current observations.

Synthetic model only; no claim about physical memory or time.
"""
import numpy as np

def run(seed, n=8, phase_length=1000, noise=0.08):
    rng = np.random.default_rng(seed)
    map_a = np.roll(np.arange(n), 1)
    map_b = np.roll(np.arange(n), 3)
    sig_a = np.array([1., 0., 0., 0.])
    sig_b = np.array([0., 1., 0., 0.])
    sig_partial = np.array([1., 1., 0., 0.])
    # Deliberately resembles A while the actual mapping is B.
    sig_false = np.array([0.97, 0.03, 0., 0.])
    phases = [
        ("learn_A", map_a, sig_a),
        ("learn_B", map_b, sig_b),
        ("return_A", map_a, sig_a),
        ("partial", None, sig_partial),
        ("false_lookalike", map_b, sig_false),
    ]
    current = np.zeros((n, n))
    episodes = {}
    history = {i: [] for i in range(n)}
    scores = {name: {"base": [], "retrieval": [], "gated": []}
              for name, _, _ in phases}

    for name, mapping, cue in phases:
        for _ in range(phase_length):
            source = int(rng.integers(n))
            true_map = (map_a if source < n // 2 else map_b) if name == "partial" else mapping
            target = int(true_map[source] if rng.random() > noise else rng.integers(n))

            base = int(np.argmax(current[source])) if current[source].sum() else -1
            best_episode, best_similarity = None, 0.0
            if episodes:
                sims = {
                    key: float(np.dot(cue, item["signature"]) /
                               (np.linalg.norm(cue) * np.linalg.norm(item["signature"]) + 1e-12))
                    for key, item in episodes.items()
                }
                key = max(sims, key=sims.get)
                best_similarity = sims[key]
                if best_similarity >= 0.75:
                    best_episode = episodes[key]["graph"]

            retrieved = base
            if best_episode is not None and best_episode[source].sum() > 0:
                retrieved = int(np.argmax(current[source] + 3.0 * best_episode[source]))

            recent = history[source][-5:]
            use_episode = (
                best_episode is not None and len(recent) >= 3 and
                sum(x == int(np.argmax(best_episode[source])) for x in recent) >= 3
            )
            gated = retrieved if use_episode else base

            scores[name]["base"].append(base == target)
            scores[name]["retrieval"].append(retrieved == target)
            scores[name]["gated"].append(gated == target)

            history[source].append(target)
            current *= 0.985
            current[source, target] += 1.0

            if name in ("learn_A", "learn_B"):
                if name not in episodes:
                    episodes[name] = {"graph": np.zeros((n, n)), "signature": cue.copy()}
                episodes[name]["graph"][source, target] += 1.0

    return {
        phase: {policy: float(np.mean(values))
                for policy, values in policies.items()}
        for phase, policies in scores.items()
    }

def main():
    phases = ["learn_A", "learn_B", "return_A", "partial", "false_lookalike"]
    policies = ["base", "retrieval", "gated"]
    results = [run(3400 + i) for i in range(60)]
    for phase in phases:
        print(phase, {
            policy: round(float(np.mean([r[phase][policy] for r in results])), 6)
            for policy in policies
        })

if __name__ == "__main__":
    main()
