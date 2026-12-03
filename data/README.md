# Dataset dictionary

`Synthetic_Retail_Weather_Data.csv` is regenerated from the exact seed-42 equations printed in the supplied full report, Topic 15. It is not the original separately supplied CSV (none was attached). `sample_20_rows.csv` is the first 20 rows, for inspection only; the validator requires the full panel.

| Field | Meaning |
| --- | --- |
| Date | Friday reporting week |
| Store | Illustrative ID 1–10 |
| Temperature_C | Simulated temperature, Celsius |
| Rainfall_mm | Nonnegative simulated rainfall, millimetres |
| Humidity_pct | Simulated relative humidity, percent |
| Promotion | 0/1 promotion indicator |
| Holiday | 0/1 holiday indicator |
| Weekly_Sales_INR | Simulated revenue, INR per store-week |

The generator uses a sinusoidal temperature/seasonal component, gamma rainfall, random humidity, promotions and November/December holiday flags. Sales are generated from a fixed linear formula with store differences, weather, promotions, holidays, seasonality and random noise. The weather correlations are partly built into the simulator. No Walmart or weather-service data was used.

Regenerate from the repo root after installation:

```bash
python -c "from retailweather.data import generate_data; generate_data().to_csv('data/Synthetic_Retail_Weather_Data.csv', index=False)"
```
