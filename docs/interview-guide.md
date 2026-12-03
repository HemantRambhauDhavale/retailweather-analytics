# Interview preparation

## 60-second overview
This academic project examines whether weather information can help explain weekly sales variation. The reproducible implementation uses 1,560 simulated store-week records, validates the dataset, explores patterns, and compares three regression models on a future-date holdout. Linear Regression gave the lowest RMSE of about INR 4,404 in the academic experiment. A separate portfolio extension compares a store/calendar baseline with a weather-enriched model. The project demonstrates how to avoid temporal leakage and communicate limitations. It does not claim real-world weather effects.

## Questions to prepare

| Question | Answer outline |
| --- | --- |
| Why synthetic data? | No verified observed sales were supplied. The fixed generator is transparent and repeatable, but not external evidence. |
| Why chronological split? | Simulates learning from past dates and evaluating later ones, avoids same-date leakage. |
| Why linear won? | The generated target includes mainly additive effects; one holdout favored linear. Not universally best. |
| Why Welch? | Allows unequal group variances; repeated store observations weaken independence. |
| R² vs accuracy? | R² measures explained variation relative to a mean baseline; not percentage of correct predictions. |
| MAE vs RMSE? | Both are in INR; RMSE penalizes large errors more. |
| How avoid leakage in rolling mean? | Shift by one week before calculating the four-week window. |
| Why different PPT results? | Earlier daily exercise has different dataset and validation; it is not reproduced here. |
| Why one-hot store? | An ID is a category, not an inherently ordered numeric measurement. |
| Does weather add value? | In the separate synthetic split, linear RMSE improves against a matched baseline; real data needed. |
| What would you do next? | Acquire actual POS and archived forecast data, rolling evaluation, uncertainty and decision cost pilot. |
| How did you automate checks? | pytest validates data, chronology, output metrics and forecast lags; CI YAML reruns on push/PR, not yet remotely executed. |

Before interview: run the CLI, read every module and explain the equations and results. Describe your actual original contributions and the AI-assisted repository extension separately; do not claim unperformed deployments or business savings.
