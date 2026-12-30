# India River Water Quality Analysis

**Sachin Sharma | Data Analytics Portfolio Project**

An end-to-end analysis of 2021 surface-water monitoring observations from 10 selected Indian states and jurisdictions, using Python and Microsoft Power BI. The project includes raw and cleaned data, a reproducible Jupyter notebook, analytical outputs, a Python dashboard, a two-page Power BI report and a 17-slide presentation.

## Dashboard previews

### Power BI — Water Quality Overview

![Power BI Water Quality Overview](outputs/dashboard/power_bi_overview.png)

### Power BI — Data Quality & Key Insights

![Power BI Data Quality and Key Insights](outputs/dashboard/power_bi_key_insights.png)

[Download the Power BI report (.pbix)](outputs/dashboard/India_River_Water_Quality_Dashboard.pbix) · [Final portfolio presentation (.pptx)](outputs/reports/India%20River%20Water%20Quality%20Analysis%20%E2%80%93%20Final%20Portfolio%20Presentation.pptx)

### Python dashboard

![Python analytical dashboard](outputs/dashboard/final_dashboard.png)

## Dataset and source

| Metric | Value |
|---|---:|
| Observations | 10,380 |
| Cleaned columns | 15 |
| States/jurisdictions | 10 |
| Analysis period | Jan–Dec 2021 |
| Duplicate records | 0 |
| BOD readings available | 9,293 (89.5%) |
| Fecal Coliform readings available | 7,733 (74.5%) |
| Total Coliform readings available | 1,849 (17.8%) |

**Source:** Central Pollution Control Board (CPCB), [Surface Water Quality (Manual – Biological Parameters)](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-biological-parameters-cpcb), via the National Water Data Portal, National Water Informatics Centre, Ministry of Jal Shakti, Government of India. The resource series is labelled 2021–2025; the files analyzed here contain 2021 observations. See the [portal copyright policy](https://nwdp.nwic.gov.in/en/footer/copyrightPolicy). Data credit remains with its source; the analysis and visualizations are derived from the supplied dataset.

The dataset includes BOD (mg/L), fecal coliform and total coliform (MPN/100mL). Not all surface-water stations are independently verified as river-only sites. Missing readings are retained rather than imputed with zero.

## Key findings

- Delhi had the highest average BOD and fecal coliform among the monitored observations.
- West Bengal had the highest average total coliform, with substantial missing coverage and extreme values.
- October had the highest number of monitoring records.
- The station-level Spearman correlation between average BOD and fecal coliform was approximately **0.0285** (550 eligible station groups), indicating a negligible monotonic relationship.

These are comparisons of available observations, not statewide pollution rankings or proof of causation or regulatory compliance.

## Project structure

```text
├── README.md
├── requirements.txt
├── data/
│   ├── raw_data/biological/       # 10 CPCB CSVs
│   └── clean_data/                # Consolidated cleaned CSV
├── docs/                         # Methodology, data dictionary and insights
├── notebooks/
│   └── river_water_quality_analysis.ipynb
└── outputs/
    ├── charts/                   # Individual analytical charts
    ├── dashboard/                # Python script, dashboard images and PBIX
    ├── reports/                  # Final 17-slide presentation
    └── summaries/                # CSV analysis results
```

## Run the project

Python 3.12 is recommended. From the repository root:

```bash
python -m pip install -r requirements.txt
python -m notebook
```

Open [notebooks/river_water_quality_analysis.ipynb](notebooks/river_water_quality_analysis.ipynb) and choose **Restart Kernel and Run All Cells**. It locates the project folders automatically and regenerates the cleaned CSV, charts and summary files.

To build the Python dashboard from the summaries:

```bash
python outputs/dashboard/dashboard.py
```

For non-interactive execution, set the Matplotlib backend to Agg. The saved Power BI report can be opened in Power BI Desktop on Windows. If you refresh after downloading the repository, use Data Source Settings → Change Source to select [the local cleaned CSV](data/clean_data/india_water_quality_cleaned.csv). Screenshots above can be viewed without Power BI.

## Documentation and results

- [Project overview](docs/project_overview.md)
- [Dataset description](docs/dataset_description.md)
- [Methodology](docs/methodology.md)
- [Business insights](docs/business_insights.md)
- [Project conclusion](docs/project_conclusion.md)
- [Folder structure](docs/folder_structure.md)
- [Key findings (CSV)](outputs/summaries/final_key_findings.csv)
- [Data quality report (CSV)](outputs/summaries/data_quality_report.csv)

## Tools

Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, Microsoft Power BI.

## Limitations and future work

Monitoring coverage differs across states and parameters; total coliform has 82.2% missing readings. Future work could include additional jurisdictions and years, verified waterbody classifications, chemical and physical indicators, and uncertainty-aware comparisons. The project does not establish sources of contamination.

**Author:** Sachin Sharma — Aspiring Data Analyst.
