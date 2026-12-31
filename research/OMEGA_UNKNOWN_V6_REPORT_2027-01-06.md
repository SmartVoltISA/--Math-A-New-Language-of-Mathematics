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
- Known additive false-positive rate: **1.69%**.
- Interaction recall: **39.51%**.
- By correlation: rho=0: FPR 1.50%, recall 50.37%; rho=.4: FPR .50%, recall 51.19%; rho=.8: FPR 3.50%, recall 41.22%; rho=.95: FPR 1.25%, recall 15.25%.
- By family: product 81.51%; sin_tanh 42.84%; localized 4.04%; threshold 18.49%; cross_rational 41.15%; oscillatory 14.84%; double_interaction 73.70%.
- By amplitude: 0.10 → 27.85%; 0.20 → 40.35%; 0.35 → 50.33%.
- By sample size: N=120 → 36.68%; N=240 → 42.34%.

## Interpretation
The detector is evaluated against additive controls at matching correlation levels. Therefore a high false-positive rate would expose correlation confounding rather than be hidden by a single global threshold. Recall is not universal: it depends on interaction form, amplitude, noise and available independent variation. When x and z are strongly correlated, the data may not contain enough independent variation to identify their joint effect reliably.

## Status
**PARTIAL_SUCCESS** — synthetic benchmark only; not an empirical or universal interaction detector.

## Limitations
- Synthetic data only.
- Polynomial interaction model may miss forms poorly represented by a degree-3 basis.
- At high correlation, interaction and additive components can become weakly identifiable.
- Calibration is conditional on tested rho, sample size and noise grid.
