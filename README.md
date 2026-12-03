# RetailWeather Analytics

**Weather-aware retail sales analysis · Python · Business statistics · Machine learning**

A reproducible academic portfolio project exploring how weather, store characteristics and promotional activity relate to weekly retail sales. The workflow starts from a deterministic synthetic dataset, validates it, evaluates competing regression models on later dates, and produces business-oriented charts and a rolling forecast benchmark.

> **Data transparency:** 100% synthetic teaching data. No real retailer, weather station or actual revenue is represented. These results demonstrate a method, not a causal or production-ready forecast.

## Project presentation

<p align="center">
  <img src="docs/assets/team-presentation.jpg" alt="Original classroom photograph of the three project team members presenting the weather and retail sales project" width="1000">
</p>

*Original classroom presentation photograph, recovered from Appendix B of the earlier academic report. The slide in this photograph refers to the separate daily demonstration, not the weekly results below. The image is cropped to remove the location overlay and enrollment numbers; no people were generated or replaced. See [photo provenance and credits](docs/credits.md).*

[View original competition poster (A1, PDF)](docs/poster/competition-poster-original-redacted.pdf) · [Read technical report](docs/report/technical-report.pdf) · [View presentation](docs/presentation/retailweather-presentation.pdf) · [Open notebook](notebooks/retail_weather_analysis.ipynb)

## Results at a glance

| Store-week observations | Stores | Weeks | Best academic test RMSE |
| ---: | ---: | ---: | ---: |
| 1,560 | 10 | 156 | INR 4,403.59 |

![Weekly sales trend](results/figures/01_sales_trend.png)

## Business problem

Retail planners need to anticipate changes in demand before ordering inventory, scheduling staff and planning promotions. Weather may contain useful information, but store differences, seasonal timing and campaigns also affect sales. This project investigates how to test those relationships and compare predictive methods rather than relying on intuition alone.

**What was built:** an end-to-end Python analytics workflow with a seeded data generator, input validation, exploratory analysis, inference, model comparison, and a simple time-series baseline.

**Why:** a chronological evaluation is more representative of a later-period prediction task than a random split. Transparent baselines and reproducible outputs help stakeholders interpret the models without mistaking association for causation.

## Workflow

```mermaid
flowchart LR
    A[Seeded synthetic CSV] --> B[Validate schema and keys]
    B --> C[EDA and descriptive statistics]
    C --> D[Correlation and Welch test]
    B --> E[Chronological split]
    E --> F[Train three regressors]
    F --> G[Compare R2 MAE RMSE]
    B --> H[Lagged moving average]
    G --> I[Business interpretation]
    H --> I
```

## Technology stack

| Tool | Purpose |
| --- | --- |
| Python | Modular command-line workflow |
| NumPy | Reproducible random generation and numerical operations |
| pandas | CSV processing, data validation and aggregation |
| SciPy | Welch's unequal-variance t-test |
| scikit-learn | Regression, encoding and evaluation metrics |
| Matplotlib | Reproducible charts |
| Jupyter | Guided, executable analysis notebook |
| pytest / GitHub Actions | Automated checks and proposed CI workflow |

## Quick start

Python 3.11–3.13 (supported by declared project metadata); local execution verified on Python 3.13.5 with the pinned dependency versions. GitHub CI is configured for Python 3.11 and 3.13; remote runs are not yet verified.

```bash
python -m venv .venv
```

Activate on Linux/macOS: `source .venv/bin/activate`  
Activate on Windows PowerShell: `.venv\Scripts\Activate.ps1`

```bash
python -m pip install -e .
python -m retailweather --input data/Synthetic_Retail_Weather_Data.csv --output results
python -m pip install -r requirements-dev.txt
python -m pytest -q
```

Omit `--input` to regenerate the original seeded panel in memory. For the notebook, run `jupyter notebook notebooks/retail_weather_analysis.ipynb` after running `python -m pip install notebook` (or open it in VS Code with a Python/Jupyter kernel). Install the editable package first. Outputs are overwritten in the chosen output folder, not in the input CSV.

## Dataset

156 Friday reporting dates, 2021-01-01 to 2023-12-22, across 10 illustrative stores. Eight columns include date, store, temperature (C), rainfall (mm), humidity (%), binary promotion and holiday flags, and weekly sales (INR). See [data dictionary and generation details](data/README.md). No missing values or duplicate store-week keys were found.

## Findings — reproduced academic experiment

Training: 1,050 rows through 2022-12-30. Testing: 510 rows from 2023-01-06. Models use the same features and holdout; store is numeric to preserve the original appendix.

| Model | Test R² | MAE (INR) | RMSE (INR) |
| --- | ---: | ---: | ---: |
| **Linear Regression** | **0.5906** | **3,466.62** | **4,403.59** |
| Decision Tree | 0.4706 | 3,987.59 | 5,007.52 |
| Random Forest | 0.5489 | 3,643.08 | 4,622.57 |

![Model comparison](results/figures/06_model_comparison.png)

- Mean sales: INR 54,910.58 per store-week; sample SD INR 6,615.53.
- Pearson correlation with sales: temperature +0.4689; rainfall -0.2633; humidity -0.0742.
- Rainy vs dry mean sales: INR 54,254.24 vs 56,085.89; Welch t = -5.3259, p ≈ 1.20e-7. Repeated store observations weaken the independent-sample assumption; the test is educational only.
- Trailing four-week mean: one-step MAE INR 1,491.45 on last 26 weeks; INR 1,455.69 on last 32 weeks. This is an across-store mean, not an individual-store forecast; errors are not directly comparable to the regressors.

## Portfolio extension — separate experiment

The packaged workflow also runs a new 80/20 chronological comparison (1,240 train / 320 test rows). Store IDs are one-hot encoded in training-only pipelines; calendar sine/cosine features are added to every model and the store/calendar/promotion baseline. This is **not** the same experiment as either original report.

| Model | Test R² | RMSE (INR) |
| --- | ---: | ---: |
| Linear Regression + weather | 0.6718 | 3,999.18 |
| Decision Tree + weather | 0.4745 | 5,060.18 |
| Random Forest + weather | 0.6102 | 4,357.83 |
| Store/calendar baseline | 0.5810 | 4,518.42 |

Weather-enriched linear regression reduces RMSE by about 11.5% versus the matched linear baseline **on this synthetic split**. Weather is part of the data-generation equation, so this improvement cannot establish real-world value.

## Challenges and solutions

| Challenge | Design response |
| --- | --- |
| No verified real POS/weather data | Explicit synthetic generator, fixed seed, clear provenance |
| Risk of mixing daily and weekly results | Use only the reproducible weekly panel for public results |
| Temporal leakage | Split by date; lag moving average before rolling; fit transforms on training data |
| Arbitrary numeric store identifiers | Keep original for reproduction, use one-hot encoding in extension |
| Model selection without a reference | Report common metrics, add matched calendar/store baseline |
| Overclaiming statistical significance | Document repeated-measure and synthetic-data limitations |

## Business interpretation

Potential applications include inventory and promotion planning, after independent validation with actual POS and local forecast records. Staffing requires footfall or transaction data, and stock decisions require category demand and lead times. Before deployment, compare rolling-origin errors by store, quantify uncertainty and evaluate stockout/waste costs. No financial savings or deployed system are claimed.

## Repository guide

```text
retailweather-analytics/
├── .github/workflows/ci.yml
├── data/                     # Full CSV, sample and dictionary
├── src/retailweather/         # Generation, analysis, plots, CLI
├── notebooks/                # Executable, saved analysis
├── tests/                    # Data and model regression checks
├── results/                  # Computed metrics, predictions and figures
├── docs/
│   ├── assets/               # Original presentation photo and poster preview
│   ├── report/               # Public technical report
│   ├── poster/               # Public poster
│   └── presentation/         # Public slide deck
├── pyproject.toml
├── requirements.txt
└── README.md
```

- [Technical report (PDF)](docs/report/technical-report.pdf) · [Markdown](docs/report/technical-report.md)
- [Poster (PDF)](docs/poster/retailweather-poster.pdf)
- [Presentation (PPTX)](docs/presentation/retailweather-presentation.pptx) · [PDF](docs/presentation/retailweather-presentation.pdf)
- [Notebook](notebooks/retail_weather_analysis.ipynb)
- [Source reconciliation](docs/source-notes.md) · [Interview preparation](docs/interview-guide.md) · [Credits](docs/credits.md)
- [Local verification](docs/verification.md)

## Academic competition poster

[![Preview of original A1 academic competition poster (privacy-redacted)](docs/assets/competition-poster-preview.png)](docs/poster/competition-poster-original-redacted.pdf)

The original competition layout is preserved in this privacy-redacted copy. It reports a slightly different random-forest score and uses a 32-week moving-average window; refer to [source reconciliation](docs/source-notes.md) before comparing metrics. The [portfolio poster](docs/poster/retailweather-poster.pdf) instead uses the canonical reproduced experiment.

## Academic provenance

MCA Semester I, Business Statistics Using Python, MIT-ADT University (AY 2026–27). Original team presentation/poster credits are preserved in `docs/credits.md`. The public repository is a reconstructed and extended portfolio implementation based on the supplied academic materials; individual contributions should be described accurately. Original academic documents are retained locally in an ignored `academic-originals-private/` folder within the extracted project. Do not upload that folder manually. See [START-HERE.txt](START-HERE.txt) for publication instructions. No open-source license is asserted without the contributors' approval.
