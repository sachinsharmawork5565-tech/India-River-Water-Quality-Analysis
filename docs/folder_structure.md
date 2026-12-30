# Project folder structure

```text
├── README.md
├── requirements.txt
├── data/
│   ├── raw_data/
│   │   └── biological/     # 10 original CPCB data files
│   └── clean_data/
│       └── india_water_quality_cleaned.csv
├── docs/
│   ├── project_overview.md
│   ├── dataset_description.md
│   ├── methodology.md
│   ├── business_insights.md
│   ├── project_conclusion.md
│   └── folder_structure.md
├── notebooks/
│   └── river_water_quality_analysis.ipynb
└── outputs/
    ├── charts/             # Individual analytical charts
    ├── dashboard/          # Dashboard script, PNG previews and Power BI file
    ├── reports/            # Final presentation
    └── summaries/          # Tabular analytics results
```

Raw and cleaned data are separate. The notebook produces analysis tables and charts; the dashboard script reads the summaries. The repository includes both Power BI page screenshots and the original PBIX, as well as the final presentation. Empty folders for future chemical, physical and metadata datasets are not tracked.

Created by Sachin Sharma.
