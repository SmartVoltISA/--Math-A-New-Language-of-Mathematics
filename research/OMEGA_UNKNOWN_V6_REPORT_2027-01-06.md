# Ω-UNKNOWN v6 — correlated inputs and interaction detection

Date: 2027-01-06

## Question
Can a held-out improvement from an interaction model identify a genuine relationship between two variables when x and z are themselves correlated?

## Design
- Correlation levels: [0.0, 0.4, 0.8, 0.95].
- Sample sizes: [120, 240]; noise SD: [0.04, 0.1].
- Calibration: 1600 additive-only episodes, with a separate 99th-percentile threshold for each correlation/sample-size/noise cell.
- Test: 6976 episodes (1600 additive controls; 5376 interaction episodes).
- Interaction families: product, sin_tanh, localized, threshold, cross_rational, oscillatory, double_interaction; amplitudes [0.1, 0.2, 0.35].
- Models compared on held-out data: additive polynomial terms in x and z versus a joint degree-3 polynomial model.

## Results
- Known additive false-positive rate: **1.75%**.
- Interaction recall: **33.67%**.
- By correlation: rho=0: FPR 2.00%, recall 49.03%; rho=.4: FPR .75%, recall 41.29%; rho=.8: FPR 2.00%, recall 32.89%; rho=.95: FPR 2.25%, recall 11.46%.
- By family: product 77.86%; sin_tanh 31.90%; localized 1.69%; threshold 11.59%; cross_rational 36.59%; oscillatory 6.25%; double_interaction 69.79%.
- By amplitude: 0.10 → 20.26%; 0.20 → 34.49%; 0.35 → 46.26%.
- By sample size: N=120 → 30.43%; N=240 → 36.90%.

## Interpretation
The detector is evaluated against additive controls at matching correlation levels. False-positive rate remains low, but detection recall falls as correlation rises. Recall is also strongly dependent on interaction form and amplitude. In particular, localized and oscillatory interactions are poorly detected by this degree-3 polynomial comparison. At rho=.95, the available independent variation is limited and the interaction becomes difficult to identify.

## Status
**PARTIAL_SUCCESS** — synthetic benchmark only; not an empirical or universal interaction detector.

## Limitations
- Synthetic data only.
- Polynomial interaction model may miss forms poorly represented by a degree-3 basis.
- At high correlation, interaction and additive components can become weakly identifiable.
- Calibration is conditional on tested rho, sample size and noise grid.
