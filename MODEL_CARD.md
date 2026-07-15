# Model card

## Intended use

This project is an educational comparison of fraud classifiers on the public ULB
credit-card dataset. It is not a production fraud decision system and must not be
used to block transactions or make decisions about individuals.

## Data and validation

- 284,807 anonymized transactions collected over two days.
- 492 positive cases (0.172%).
- Scaling is fitted on the training partition only; SMOTE is applied only to training data.
- The current benchmark uses a stratified random holdout. Because the public data has
  limited temporal context, it does not establish performance under drift.

## Important limitations

- PCA-anonymized features make causal or behavioral interpretation impossible.
- Dataset `Time` is elapsed seconds, not verified local wall-clock time.
- Transaction amount is an exposure proxy, not proven financial loss.
- Results from a two-day historical sample do not establish production performance.
- A real deployment requires temporal validation, calibration, cost analysis, drift
  monitoring, human review, privacy controls, and fairness assessment.
