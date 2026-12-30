# India River Water Quality Analysis

## Project Overview

This project analyzes biological water quality monitoring data from 10 selected states of India. The objective is to identify patterns, compare water quality indicators, and generate meaningful insights through Python-based data analysis and visualization.

## Project Objectives

- Analyze river water quality using biological parameters.
- Compare water quality across different states and monitoring stations.
- Study monthly monitoring patterns.
- Identify locations with relatively higher BOD and coliform readings.
- Generate data-driven observations and recommendations.

## Dataset Information

| Attribute | Details |
|---|---|
| Total Records | 10,380 |
| Total Columns | 15 |
| States Covered | 10 |
| Analysis Period | January–December 2021 |
| Data Format | CSV |

### Water Quality Parameters

- **BOD:** Biochemical Oxygen Demand (mg/L)
- **Fecal Coliform:** MPN/100mL
- **Total Coliform:** MPN/100mL

## Tools and Technologies

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Project Structure

```text
India_River_Water_Quality_Analysis/
│
├── data/
│   ├── raw_data/
│   │   ├── biological/
│   │   ├── chemical/
│   │   ├── metadata/
│   │   └── physical/
│   │
│   └── clean_data/
│       └── india_water_quality_cleaned.csv
│
├── docs/
│   ├── project_overview.md
│   ├── dataset_description.md
│   ├── methodology.md
│   ├── business_insights.md
│   ├── project_conclusion.md
│   └── folder_structure.md
│
├── notebooks/
│   └── river_water_quality_analysis.ipynb
│
├── outputs/
│   ├── charts/
│   ├── dashboard/
│   ├── reports/
│   └── summaries/
│
└── README.md
```

## Key Findings

- Delhi recorded the highest average BOD and Fecal Coliform values among the analyzed states.
- West Bengal recorded the highest average Total Coliform value.
- March recorded the highest monthly average Fecal Coliform value.
- May recorded the highest monthly average Total Coliform value, based on the available observations.
- October had the highest number of monitoring records.

These findings describe the available dataset and should be interpreted alongside differences in monitoring coverage and missing values.

## Dashboard and Visualizations

The project includes:
- State-wise water quality comparisons.
- Monthly water quality trends.
- Station-wise comparisons.
- BOD and Fecal Coliform relationship analysis.
- Key performance indicators and an overall dashboard.

Generated charts and dashboard files are available in the `outputs/` directory.

## Documentation

Detailed project documentation is available in the `docs/` folder:

- Project Overview
- Dataset Description
- Methodology
- Business Insights
- Project Conclusion
- Folder Structure

## Limitations

- The analysis covers 10 selected states rather than all of India.
- The cleaned dataset used for analysis covers 2021.
- Several observations contain missing parameter values.
- The analysis identifies patterns but does not establish the causes of water contamination.

## Future Scope

- Include additional states and more recent monitoring records.
- Integrate chemical and physical water quality parameters.
- Build an interactive dashboard using Power BI.
- Apply statistical techniques and machine learning for further investigation.
- Improve geographical analysis of monitoring stations.

## Project Author

**Created by:** Sachin  
**Role:** Aspiring Data Analyst  
**Project:** India River Water Quality Analysis


## Interactive Power BI Dashboard

### Water Quality Overview

![Power BI Overview](outputs/dashboard/power_bi_overview.png)

### Data Quality & Key Insights

![Data Quality and Insights](outputs/dashboard/power_bi_key_insights.png)