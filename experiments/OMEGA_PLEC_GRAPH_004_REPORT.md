# Ω × PLEC Graph 004 — Structural Memory Test

Status: completed exploratory simulation. This experiment was not preregistered before first execution; treat as exploratory, not confirmatory evidence.

## Design

- Topologies: ER, small-world ring-lattice rewired at p=0.15, and four-community modular.
- Sizes: 64 and 128 nodes.
- 30 paired seeds per topology-size cell; 180 graph instances.
- Seven arms; 1,260 arm-runs total; 80 steps; TTL=3.
- Phases: formation (steps 0–44), washout (45–59), rechallenge (60–79).
- One edge swap per birth of state |.
- Birth requires mixed +1/-1 neighbours. Feedback arm raises birth probability according to the fraction of incident durable rewired edges.
- Random controls receive the exact per-step birth-count schedule from their paired local arm.

Arms:
1. state_only: same birth schedule as persistent_local, no rewiring.
2. transient_local: local edge swaps restored when the corresponding | expires.
3. transient_random: random edge swaps, matched to transient_local.
4. persistent_local: local edge swaps remain after | expires.
5. persistent_random: random edge swaps, matched to persistent_local.
6. feedback_local: persistent local swaps and feedback from durable rewired edges to future birth probability.
7. feedback_random: random swaps, matched to feedback_local.

Control validation: 540 paired local-vs-random comparisons; zero mismatches in total births and successful edge swaps.

Mean initial degree:
- ER N64: 6.045; N128: 6.042
- Small-world N64: 6.000; N128: 6.000
- Modular N64: 5.833; N128: 6.129

## Primary result

Paired differences in largest zero-state component fraction (local minus matched random), averaged across 180 paired graph instances. Values are percentage points; intervals are approximate 95% normal intervals.

| Mechanism | Active phase | Washout | Rechallenge | Final |
|---|---:|---:|---:|---:|
| Transient local | +2.188 [1.993, 2.384] | +0.064 [0.035, 0.093] | +1.523 [1.320, 1.727] | +1.949 [1.446, 2.452] |
| Persistent local | +2.592 [2.397, 2.788] | +0.101 [0.070, 0.132] | +2.031 [1.752, 2.310] | +1.719 [1.315, 2.122] |
| Feedback local | +3.464 [3.236, 3.692] | +0.170 [0.132, 0.208] | +2.405 [2.089, 2.722] | +1.940 [1.519, 2.362] |

Persistent-local versus static, with matched birth schedule:
- Active phase: +4.667 pp [4.296, 5.038]
- Washout: +0.105 pp [0.074, 0.137]
- Rechallenge: +2.513 pp [2.131, 2.894]
- Final: +1.979 pp [1.538, 2.421]

## Rechallenge by topology and size

Local minus matched random, percentage points:
- Persistent local: ER N64 +1.143; ER N128 +1.375; SW N64 +1.839; SW N128 +2.107; MOD N64 +2.323; MOD N128 +3.397.
- Feedback local: ER N64 +2.013; ER N128 +2.574; SW N64 +1.641; SW N128 +1.361; MOD N64 +3.844; MOD N128 +2.999.

## Interpretation

The strongest result is feedback_local: its rechallenge-phase largest-component fraction exceeds the matched random feedback control by about 2.40 percentage points (approximate 95% CI 2.09 to 2.72 pp). Persistent_local also exceeds its matched random control by about 2.03 pp.

This is compatible with structural memory in a limited operational sense: durable, locally placed edge changes affect later cluster formation after the original states have disappeared.

Important limitation: the fraction of rechallenge births touching at least one rewired edge is close to saturation in both persistent local and random arms. It is not a useful discriminator and is not used as primary evidence.

This does NOT establish a universal memory law, physical self-organization, spontaneous emergence of Ω₀, or a general theory. The graph is a finite toy model; topology and update rules are chosen by the experimenter. Independent replication, preregistration, broader parameter sweeps, and a more discriminating memory metric are required.

Raw CSV and full summary are attached separately in the conversation; raw CSV is not committed in this repository.
