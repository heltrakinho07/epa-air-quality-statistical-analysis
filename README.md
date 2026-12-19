# EPA Air Quality Statistical Analysis

[English](README.md) · [Português](README.pt.md)

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy&logoColor=white) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat) ![Seaborn](https://img.shields.io/badge/Seaborn-4C78A8?style=flat) ![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat&logo=scipy&logoColor=white) ![Jupyter Notebook](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat&logo=jupyter&logoColor=white) ![Tableau](https://img.shields.io/badge/Tableau-ready-E97627?style=flat&logo=tableau&logoColor=white) ![GeoPandas](https://img.shields.io/badge/GeoPandas-optional-139C5A?style=flat) ![Plotly](https://img.shields.io/badge/Plotly-optional-3F4F75?style=flat&logo=plotly&logoColor=white)

**Environmental data science · Descriptive statistics · Carbon monoxide (CO)**

An independent, AI-assisted portfolio analysis inspired by the Google Advanced Data Analytics descriptive statistics lab. Using two matching teaching samples derived from EPA AirData, this project examines CO-specific AQI, sample coverage, concentration association, statistical outliers and a logarithmic transformation.

## Results at a glance

| Observations | Jurisdictions | Mean AQI | Median AQI | Max AQI |
|---:|---:|---:|---:|---:|
| 260 | 52 | 6.76 | 5 | 50 |

| Statistic | Result |
|---|---:|
| Mode | 2 |
| Sample standard deviation | 7.06 |
| Q1 / Q3 | 2 / 9 |
| IQR | 7 |
| IQR flags | 14 (5.38%) |
| Mean without flagged observations | 5.50 |
| Adjusted skewness, original → log1p | 2.69 → 0.53 |
| Pearson correlation: CO mean vs AQI | 0.960 |
| Observed AQI 0–50 | 260 / 260 |

### Main findings

- All readings refer to **1 January 2018**, so temporal trends cannot be inferred.
- The distribution is right-skewed; the matched transformed sample is exactly `log(1 + AQI)` within floating-point tolerance.
- 14 observations lie above the 19.5 IQR fence. These are statistical flags, not verified errors; keep them in the primary analysis.
- The jurisdictions are unevenly represented: California alone contributes 66 observations. The 52 labels include DC and Puerto Rico, not 52 states.
- The maximum AQI of 50 occurred in Phoenix, Arizona. The sample's CO-specific index values all fall in the 0–50 range; this is not a finding about current or overall US air quality.
- The concentration/AQI association is descriptive, not causal or a validation of how the EPA calculates AQI.

## Visual analysis

![Distribution with original and log-transformed AQI](visualizations/distribution.svg)

![IQR outliers and fence](visualizations/outlier_review.svg)

![Sample coverage](visualizations/sample_coverage.svg)

![Jurisdiction sample means](visualizations/jurisdiction_comparison.svg)

![Concentration scatterplot](visualizations/concentration_scatter.svg)

![Sensitivity analysis](visualizations/sensitivity.svg)

## Deliverables

| Resource | Purpose |
|---|---|
| [Jupyter notebook](notebooks/01_descriptive_statistics.ipynb) | Analysis code with recorded Python outputs and EN/PT annotations |
| [Executive summary (EN)](reports/executive_summary.en.md) · [PT](reports/executive_summary.pt.md) | Stakeholder-oriented findings and recommendations |
| [Statistics CSV](results/descriptive_statistics.csv) · [JSON](results/summary.json) | Reproducible numeric results and input hashes |
| [Jurisdiction summary](results/jurisdiction_summary.csv) · [Frequency table](results/aqi_frequency.csv) | Aggregate data |
| [Python analysis](src/analysis.py) | Data validation, statistics and figures |
| [Tableau-ready aggregate](tableau/README.md) | Scatterplot data and instructions; not published on Tableau Public |
| [Plotly / GeoPandas extensions](extensions/README.md) | Optional interactive and geographic visualizations, not executed |
| [Input documentation](data/README.md) | Authorized CSV inputs, schema, provenance |

## Reproduce

Obtain the two original course CSVs and place them in the `data/` folder as described in [the input guide](data/README.md). The raw teaching files are not redistributed. The outputs were generated using Python, Pandas, NumPy, Matplotlib, Seaborn and SciPy. Jupyter is the notebook format; run it once dependencies and inputs are in place. The notebook outputs were captured by executing its Python cells sequentially, not by a Jupyter kernel. Optional tools are identified in the technology badges.

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/analysis.py --raw data/c4_epa_air_quality.csv --log data/modified_c4_epa_air_quality.csv
python -m unittest discover -s tests -v
```

For the notebook and optional tools: `pip install -r requirements-optional.txt`.

## Sources and scope

- [EPA AirData](https://www.epa.gov/outdoor-air-quality-data) — underlying public environmental data.
- [AirNow AQI basics](https://www.airnow.gov/aqi/aqi-basics/) — AQI contextual interpretation.
- Google Advanced Data Analytics / Coursera — two pedagogically modified sample files supplied with the statistics exercises.

This is a limited, single-day educational sample, not an EPA report, national representative survey, compliance assessment or live public-health dashboard. No location coordinates or boundary files were provided. No software or dataset license is asserted for third-party materials.
