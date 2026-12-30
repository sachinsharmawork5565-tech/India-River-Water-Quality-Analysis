# Dataset Description
## India River Water Quality Analysis

### 1. Dataset Overview

This project uses water quality monitoring data collected from different states of India.

The dataset contains biological water quality parameters used to understand and evaluate the condition of river water at different monitoring stations.

The analysis focuses on three major parameters:
- Biochemical Oxygen Demand (BOD)
- Fecal Coliform (FC)
- Total Coliform (TC)

### 2. Data Sources and Organization

Source: CPCB, [Surface Water Quality (Manual – Biological Parameters)](https://nwdp.nwic.gov.in/dataset/surface-water-quality-manual-biological-parameters-cpcb), via the National Water Data Portal. See the [portal copyright policy](https://nwdp.nwic.gov.in/en/footer/copyrightPolicy). The catalog covers 2021–2025; the supplied files contain observations from 2021.

The raw data is organized into 10 state-wise CSV files stored in:

`data/raw_data/biological/`

The files represent monitoring records from:
- Assam
- Bihar
- Delhi
- Haryana
- Maharashtra
- Madhya Pradesh
- Rajasthan
- Uttarakhand
- Uttar Pradesh
- West Bengal

The 10 raw files contain a combined total of 10,380 records.

### 3. Cleaned Dataset

The consolidated cleaned dataset is stored at:

`data/clean_data/india_water_quality_cleaned.csv`

**Dataset details:**

| Attribute | Details |
|---|---|
| Total Records | 10,380 |
| Total Columns | 15 |
| States Covered | 10 |
| Analysis Period | 1 January 2021 – 31 December 2021 |
| File Format | CSV |

### 4. Dataset Columns

The cleaned dataset contains the following 15 columns:

1. SlNo
2. Station
3. Agency
4. State LGD Code
5. State
6. District LGD Code
7. District
8. Tehsil
9. Latitude
10. Longitude
11. Data Acquisition Time
12. Biochemical Oxygen Demand (mg/L)
13. Fecal Coliform (MPN/100mL)
14. Total Coliform (MPN/100mL)
15. Source State

### 5. Important Water Quality Parameters

**Biochemical Oxygen Demand (BOD)**

BOD measures the amount of oxygen required by microorganisms to break down organic matter in water. Higher BOD values can indicate greater organic pollution.

**Fecal Coliform (FC)**

Fecal Coliform bacteria are indicators that may suggest contamination from human or animal waste.

**Total Coliform (TC)**

Total Coliform measures a broader group of bacteria. It is commonly used as an indicator of possible contamination.

### 6. Data Cleaning and Preparation

The raw dataset originally contained 23 columns.

During preparation:
- Eight additional geographical hierarchy columns were removed.
- Chemical Oxygen Demand (COD) was excluded from this biological-parameter analysis.
- A `Source State` column was added to retain source-file information.
- State-wise files were consolidated into one cleaned dataset.

The resulting dataset contains 15 columns and 10,380 records.

### 7. Missing Values

The cleaned dataset contains missing values in some columns:

| Column | Missing Records | Missing Percentage |
|---|---:|---:|
| Tehsil | 26 | 0.3% |
| BOD | 1,087 | 10.5% |
| Fecal Coliform | 2,647 | 25.5% |
| Total Coliform | 8,531 | 82.2% |

These missing values are important limitations when interpreting averages and comparisons. Each analysis should use the available observations for the parameter being studied.

### 8. Dataset Limitations

- The analysis covers 10 selected jurisdictions, not all of India. Some stations may monitor other surface waterbodies, and station-level waterbody classifications were not independently verified.
- The cleaned dataset used in this project covers the year 2021.
- Missing values vary significantly across water quality parameters.
- Monitoring records may differ between states and stations.
- The findings indicate patterns in the available data and do not independently establish pollution sources or regulatory compliance.

### 9. Conclusion

The cleaned dataset provides a structured foundation for analyzing biological water quality indicators across selected Indian states during 2021. It supports state-wise, station-wise, and monthly analysis of BOD, Fecal Coliform, and Total Coliform.