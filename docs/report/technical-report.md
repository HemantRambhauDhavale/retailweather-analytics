# RetailWeather Analytics — Technical report

## Executive summary
This portfolio implementation reproduces a synthetic weekly retail sales exercise and separately extends it with a matched baseline. The aim is methodological: investigate associations and later-period model fit, not establish real-world weather effects.

## 1. Problem and objectives
Demand uncertainty can lead to poor inventory, staffing and promotion decisions. We demonstrate a reproducible method to quantify associations, compare regressors and test a short-horizon benchmark.

## 2. Method
Generate 1,560 observations across 10 stores and 156 Fridays using NumPy seed 42. Validate eight columns, no missing cells, unique store/date keys, nonnegative rainfall/sales and bounded humidity. Use pandas descriptive statistics, Pearson correlations and an illustrative Welch test. Train three regressors before 2023 and evaluate on 2023 dates (1,050/510 rows). The original numeric store feature is retained for reproduction. Separately evaluate a lagged four-week mean of across-store sales.

## 3. Results
Mean INR 54,910.58; SD INR 6,615.53. Temperature r=+0.4689, rainfall r=-0.2633, humidity r=-0.0742. Rainy/dry samples 1,001/559; t=-5.3259, p=1.20e-7. Independence is questionable due to repeated observations.

| Model | R² | MAE INR | RMSE INR |
| --- | ---: | ---: | ---: |
| Linear Regression | 0.5906 | 3466.62 | 4403.59 |
| Decision Tree | 0.4706 | 3987.59 | 5007.52 |
| Random Forest | 0.5489 | 3643.08 | 4622.57 |

Moving-average MAE 1,491.45 over 26 weeks (1,455.69 over 32). It forecasts the mean across stores and cannot be directly compared with per-store errors.

![Weather scatter](../../results/figures/03_weather_scatter.png)

## 4. Separate extension
Chronological 80/20 split, one-hot store, seasonal sine/cosine features, promotion and holiday flags. Matched linear baseline RMSE 4,518.42 vs weather-enriched linear RMSE 3,999.18. Improvement is specific to the synthetic mechanism. No tuning or external validation was performed.

## 5. Challenges and limitations
Missing original daily raw data prevented reproduction of the earlier slides. A seed-based weekly generator recovered the academic appendix output. Repeated measurements weaken the Welch assumption; realized weather is not a future forecast; numeric store identifiers are arbitrary; holdout is one historical split. Future real-data work needs time-aware evaluation, uncertainty intervals and operational cost analysis.

## 6. Business recommendation
Validate against authentic sales and location-matched forecast archives, compare with a store/calendar baseline, assess by store and season, then pilot under realistic stock and staffing constraints.

## 7. Conclusion
The project provides an inspectable Python analytics workflow and an honest foundation for further experimentation. See [source reconciliation](../source-notes.md) and [credits](../credits.md).
