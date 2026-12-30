# India River Water Quality Analysis
### Python Data Analytics Portfolio Project

---

## 1. Project Overview

The **India River Water Quality Analysis** project focuses on analyzing river water quality monitoring data from different states of India during 2021.

The purpose of this project is to examine important water quality parameters, identify patterns, compare recorded measurements across states, and understand monthly variations in monitoring data.

Using Python and its data analysis libraries, the dataset was inspected, cleaned, processed, analyzed, and visualized to generate meaningful insights.

## 2. Project Objectives

The main objectives of this project are:

- To understand and analyze river water quality monitoring data across different Indian states.
- To identify variations in water quality parameters.
- To examine monthly monitoring patterns.
- To compare BOD, Fecal Coliform, and Total Coliform readings.
- To identify states with higher average readings.
- To perform exploratory data analysis (EDA).
- To generate meaningful insights through data visualization.
- To provide data-driven recommendations for further investigation and monitoring.

## 3. Dataset Overview

The project uses river water quality monitoring records from different locations across India.

**Dataset Summary:**

| Attribute | Details |
|---|---|
| Total Records | 10,380 |
| Total Columns | 15 |
| States Covered | 10 |
| Data Period | January–December 2021 |
| Duplicate Records | 0 |
| Main Parameters | BOD, FC, TC |

### Important Water Quality Parameters

**1. Biochemical Oxygen Demand (BOD)**

BOD measures the amount of dissolved oxygen required by microorganisms to break down organic matter in water. Higher BOD readings can indicate greater organic pollution.

**2. Fecal Coliform (FC)**

Fecal Coliform bacteria are indicators used to assess possible contamination from human or animal waste.

**3. Total Coliform (TC)**

Total Coliform is a group of bacteria used as an indicator of possible microbial contamination in water.

## 4. Tools and Technologies Used

The project used the following technologies:

- **Python:** Main programming language.
- **Pandas:** Data cleaning, manipulation, and analysis.
- **NumPy:** Numerical calculations and data processing.
- **Matplotlib:** Data visualization and chart creation.
- **Seaborn:** Imported as a visualization library.
- **Microsoft Power BI:** Interactive dashboard; Spearman correlation is calculated using pandas/NumPy.
- **Jupyter Notebook:** Writing and executing the main analysis.
- **Visual Studio Code:** Development environment.

## 5. Project Workflow

The project followed these major steps:

1. Dataset Collection – Organizing state-wise river water quality CSV files.
2. Data Loading – Importing datasets using Pandas.
3. Data Inspection – Examining rows, columns, data types, and statistical information.
4. Data Cleaning – Checking missing values, duplicate records, and data consistency.
5. Data Processing – Combining state-wise datasets and preparing the cleaned dataset.
6. Exploratory Data Analysis (EDA) – Identifying patterns and trends.
7. Statistical Analysis – Comparing water quality parameters across states, stations, and months.
8. Data Visualization – Creating charts using Matplotlib.
9. Dashboard Development – Combining important findings into a visual dashboard.
10. Insight Generation – Interpreting results and preparing recommendations.

## 6. Key Findings

The analysis produced the following findings:

- Delhi recorded the highest average BOD reading, approximately 33.77 mg/L, among states with available observations.
- Delhi also recorded the highest average Fecal Coliform reading.
- West Bengal recorded the highest average Total Coliform reading.
- October had the highest number of monitoring observations.
- March recorded the highest monthly average Fecal Coliform reading, approximately 59,110.01 MPN/100mL.
- May recorded the highest monthly average Total Coliform reading, approximately 1,515,227.70 MPN/100mL, based on 61 observations.
- The Spearman correlation between average BOD and average Fecal Coliform readings was approximately 0.0285, indicating a very weak monotonic relationship.

These findings describe the available monitoring records and do not independently establish the causes of contamination.

## 7. Data Limitations

- The dataset contains missing values, particularly in Total Coliform and Fecal Coliform columns.
- The number of observations varies across states and months.
- Some comparisons are based on limited available readings.
- The analysis covers the year 2021.
- The analysis identifies patterns in recorded measurements but does not establish the causes of contamination.
- The findings should not be treated as a complete assessment of river water quality or regulatory compliance.

## 8. Recommendations

Based on the analysis, the following recommendations can be considered:

- Increase water quality monitoring in locations showing comparatively higher average readings.
- Improve the consistency and completeness of data collection.
- Conduct further investigation into potential sources of contamination.
- Perform regular monitoring of BOD and bacterial indicators.
- Compare water quality trends across multiple years.
- Use analytical findings to prioritize locations for further environmental assessment.

## 9. Project Deliverables

The project includes:

- Original state-wise dataset files.
- Cleaned and processed dataset.
- Jupyter Notebook containing the main analysis.
- Python dashboard script.
- Data visualization charts.
- Analytical dashboard.
- Project documentation.
- Presentation explaining the analysis and findings.

## 10. Project Author

**Created and Developed by:** Sachin Sharma  
**Role:** Aspiring Data Analyst  
**Project Category:** Python Data Analytics  
**Project Type:** Independent Portfolio Project

**Technical Contribution:**

The project involved data loading, data cleaning, preprocessing, exploratory data analysis, statistical analysis, data visualization, dashboard development, and interpretation of analytical findings using Python.

**Technologies:** Python, Pandas, NumPy, Matplotlib, Seaborn, Jupyter Notebook, Microsoft Power BI.

---

*This project was developed as part of my data analytics learning journey to demonstrate practical knowledge of Python-based data analysis and visualization.*