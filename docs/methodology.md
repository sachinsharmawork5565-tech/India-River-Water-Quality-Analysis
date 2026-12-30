# Project Methodology
## India River Water Quality Analysis

### 1. Introduction

This document explains the methodology followed during the development of the India River Water Quality Analysis project.

The project uses Python-based data analytics techniques to inspect, consolidate, clean, process, analyze, and visualize biological water quality monitoring data collected from 10 selected states of India.

The analysis focuses on the year 2021 and three major biological water quality parameters: Biochemical Oxygen Demand (BOD), Fecal Coliform (FC), and Total Coliform (TC).

### 2. Tools and Libraries

The following tools and Python libraries were used:

- Python – Main programming language.
- Pandas – Data manipulation and analysis.
- NumPy – Numerical operations and missing-value handling.
- Matplotlib – Data visualization.
- Seaborn – Visualization library imported in the project.
- Microsoft Power BI – Interactive dashboard.
- Jupyter Notebook – Development and execution environment.

### 3. Data Collection and Loading

The project uses 10 state-wise biological water quality CSV files stored in:

`data/raw_data/biological/`

The files were identified and loaded using Python's `pathlib` and Pandas libraries.

The project initially inspected the Assam dataset to understand its structure, geographical information, monitoring stations, and available parameters.

After the initial inspection, all 10 state-wise datasets were loaded for consolidation.

### 4. Initial Data Inspection

The datasets were examined using Pandas functions to understand their structure and quality.

Important functions used:

- `df.head()` – Displays the first five records.
- `df.shape` – Returns the number of rows and columns.
- `df.columns` – Displays column names.
- `df.info()` – Provides information about columns and data types.
- `df.describe()` – Generates statistical summaries.
- `df.isnull().sum()` – Identifies missing values.
- `df.duplicated().sum()` – Checks duplicate records.

The inspection also included checking monitoring stations, rivers, districts, geographical fields, date coverage, and available biological parameters.

### 5. Data Consolidation

The 10 state-wise CSV files were combined into one consolidated dataset.

The following operations were performed:

- Identified all CSV files in the biological data directory.
- Loaded each file using Pandas.
- Extracted the state abbreviation from each filename.
- Added a `Source State` column to identify the source file.
- Converted the date column into datetime format.
- Combined all datasets using `pd.concat()`.

The consolidated dataset contained 10,380 records and 24 columns before cleaning.

### 6. Data Cleaning and Preprocessing

A separate working copy of the consolidated dataset was created using:

`cleaned_df = combined_df.copy()`

The following cleaning operations were performed:

**A. Column Removal**

Nine columns were removed:

- Block
- Subtributary
- Tributary
- Basin
- River
- Village
- Local River
- SubSubtributary
- Chemical Oxygen Demand (mg/L)

The geographical hierarchy fields were excluded from the final analysis, while Chemical Oxygen Demand was outside the scope of this biological-parameter analysis.

**B. Placeholder Handling**

Placeholder values represented by `-` were converted into missing values using:

`cleaned_df = cleaned_df.replace("-", np.nan)`

**C. Date Conversion**

The `Data Acquisition Time` column was converted into datetime format to support date-based analysis.

**D. Duplicate Checking**

Duplicate records were checked using Pandas. The final cleaned dataset contained no duplicate records.

**E. Missing Value Analysis**

Missing values were identified and measured using their counts and percentages.

Missing observations were not automatically replaced with zero.

After preprocessing, the cleaned dataset contained 10,380 records and 15 columns.

The cleaned dataset was saved as:

`data/clean_data/india_water_quality_cleaned.csv`

The saved CSV file was loaded again to verify the output.

### 7. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed to identify patterns, variations, and important observations.

The analysis included:

**A. Dataset Overview**

Examined the total records, columns, data types, statistical summaries, and missing values.

**B. Monitoring Pattern Analysis**

Analyzed monitoring records across different states and months to understand the distribution of observations.

**C. BOD Analysis**

Calculated state-wise, station-wise, and monthly BOD statistics, including count, mean, median, minimum, and maximum values.

**D. Fecal Coliform Analysis**

Studied state-wise, station-wise, and monthly Fecal Coliform readings and compared their averages.

**E. Total Coliform Analysis**

Analyzed available Total Coliform readings across states, stations, and months.

**F. Station-Level Comparison**

Identified monitoring stations with higher average readings. Stations with at least six available readings were considered for filtered station-level comparisons.

### 8. Statistical Analysis

Statistical techniques were used to understand relationships between available water quality measurements.

The project included:

- Descriptive statistics.
- State-wise and month-wise comparisons.
- Station-level parameter comparisons.
- Pairwise availability analysis.
- Spearman rank correlation between average BOD and average Fecal Coliform readings.

The BOD and Fecal Coliform comparison identified 720 common station groups. A filtered analysis retained 550 station groups with at least six paired observations.

The Spearman correlation was approximately 0.0285, indicating a negligible monotonic relationship between the two station-level averages.

Spearman correlation was calculated with pandas rank correlation; the dashboard uses NumPy on the ranked values. No p-value was calculated in the final notebook.

Correlation does not establish causation.

### 9. Data Visualization

Matplotlib and Seaborn were imported for visualization. Matplotlib was used to generate the project's charts.

The visualizations included:

- Monthly monitoring trends.
- State-wise monitoring comparisons.
- State-wise average BOD.
- State-wise average Fecal Coliform.
- State-wise average Total Coliform.
- Top 15 monitoring stations for individual parameters.
- Monthly parameter trends.
- BOD versus Fecal Coliform scatter plot.
- Pairwise parameter availability comparison.

The generated charts were saved in:

`outputs/charts/`

### 10. Dashboard Development

A consolidated dashboard was developed using Python and Matplotlib.

The dashboard presents important analytical results through:

- Key performance indicators.
- State-wise water quality comparisons.
- Monthly water quality trends.
- Correlation analysis.

A two-page Power BI report was also completed, with an overview and data quality/insights page.

Dashboard files are stored in:

`outputs/dashboard/`

### 11. Summary Reports and Insight Generation

Analytical summaries were exported into CSV files for further use and reporting.

These included:

- State-wise summaries.
- Monthly monitoring summaries.
- Station-wise parameter summaries.
- Pairwise parameter comparisons.
- Data quality report.
- Final key findings.
- Business recommendations.

The generated summaries are stored in:

`outputs/summaries/`

The findings were interpreted to identify locations and periods with higher recorded readings and areas that may require further monitoring and investigation.

### 12. Limitations

- The analysis covers 10 selected states rather than all states of India.
- The cleaned dataset used in this project covers 2021.
- Missing values vary significantly across the three biological parameters.
- Monitoring coverage differs across states, stations, and months.
- Higher recorded averages indicate areas for further investigation but do not independently establish pollution sources or regulatory compliance.
- The correlation analysis identifies association, not causation.

### 13. Conclusion

The project followed a structured data analytics workflow, beginning with raw data inspection and consolidation, followed by cleaning, preprocessing, exploratory analysis, statistical analysis, and visualization.

Python libraries were used to transform state-wise biological water quality monitoring records into analytical summaries, visualizations, and business recommendations.

The methodology provides a foundation for further water quality monitoring analysis and the completed Power BI report.