# Ω-GEOMETRY Observer — reproducibility audit
Date: 2027-01-01
Scope: independent execution check of the committed v1.6 and v1.7 source files.

## Source files checked

- `experiments/omega_geometry_observer_v1_6.py`
  - fetched blob SHA: `7983329971f3069124b8fbbdbca9197ab385c3ac`
- `experiments/OMEGA_GEOMETRY_OBSERVER_V1_6.md`
  - fetched blob SHA: `44961b9e02c107e7a1cff711addd58fe4a85718a`
- `experiments/omega_geometry_observer_v1_7.py`
  - fetched blob SHA: `4003ad2cb3a98e76291ea88713ceeef0f09a8d58`
- `experiments/OMEGA_GEOMETRY_OBSERVER_V1_7.md`
  - fetched blob SHA: `feb8e840ca9e9a6bb0526efa558051f8918c1708`

The source contents were fetched from the repository before execution. The audit did not modify the engine source files.

## v1.6 result

Deterministic checks:
- `self_tests()`: **5/5 PASS**.

Default Monte Carlo invocation:
- Executed `simulate()` with the committed default arguments (`seed=20270106, trials=600, n=6`).
- Eligible geometry trials: **600**.
- Clean false isolations: **7/600 (1.17%)**.
- Clean abstentions: **22/600 (3.67%)**.
- Exact single-fault isolations: **473/600 (78.83%)**.
- Exact double-fault isolations: **520/600 (86.67%)**.

### Discrepancy with the v1.6 report

The committed v1.6 report describes four seeded campaigns and 1,350 eligible trials, with totals:
- clean false isolation: 14/1,350;
- clean abstention: 38/1,350;
- exact single-fault isolation: 1,074/1,350;
- exact double-fault isolation: 1,172/1,350.

The committed script's default `__main__` path calls `simulate()` once with 600 trials. The default run therefore does **not** reproduce the report's 1,350-trial aggregate. The 600-trial results above are the reproducible default-run result; the 1,350-trial report remains **not independently reproduced by the default runner**. The report should be accompanied by the exact four campaign seeds/commands or updated to make its aggregate reproducible.

## v1.7 result

Deterministic checks:
- `self_tests()`: **4/4 PASS**.

Seeded campaign:
- Executed `campaign()` with committed defaults (`seed=20270107, trials=160, T=24`).
- Clean sequences falsely flagged as persistent faults: **0/160**.
- Single transient outlier detected: **159/160**.
- Linear sensor drift detected: **160/160**.
- Shared state change detected without fault candidates: **157/160**.

All campaign counts match the committed v1.7 report.

## Engineering interpretation

- v1.6's deterministic tests pass, but its report's 1,350-trial aggregate is not reproduced by the committed default execution path. Do not treat the report aggregate as independently verified until the exact campaign procedure is committed and rerun.
- v1.7's deterministic tests and reported seeded campaign counts reproduce exactly.
- Both versions are synthetic numerical prototypes. These checks do not validate performance on physical sensors, real covariance estimates, or deployed systems.
- v1.7's temporal logic should be extended and tested for missing timestamps/observations. In particular, the current implementation compresses valid state estimates before adjacent-difference checks, so missing estimates can make non-adjacent time points appear adjacent. This is a known review finding, not a measured failure rate.
- Thresholds and synthetic data distributions remain design choices and require calibration against held-out clean data and representative fault scenarios.

## Next validation gates

1. Make the v1.6 1,350-trial campaign reproducible by committing the exact four seeds and invocation procedure, then rerun it.
2. Add tests for missing observations and missing timestamps to v1.7; preserve actual time indices when calculating state changes.
3. Add stratified tests for fault magnitude, multiple simultaneous faults, geometry conditioning, covariance anisotropy, and correlated/common-mode noise.
4. Report confusion matrices and uncertainty intervals, not only aggregate hit counts.
5. Keep synthetic validation separate from physical sensor validation.

## Status

**v1.7 reproducibility: PASS.**
**v1.6 deterministic checks: PASS.**
**v1.6 report aggregate reproducibility: NOT VERIFIED.**
**Physical deployment validation: NOT PERFORMED.**
