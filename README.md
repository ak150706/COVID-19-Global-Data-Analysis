# COVID-19 Global Data Analysis Dashboard

## Project Overview

This project presents an end-to-end analysis of global COVID-19 data using Python, MySQL, and Power BI. The objective is to clean, analyze, and visualize COVID-19 data to identify trends, compare countries, and create an interactive dashboard for data-driven insights.

The dataset used in this project is provided by Our World in Data (OWID), which contains country-wise information on COVID-19 cases, deaths, vaccinations, and population statistics.

---

## Objectives

- Analyze global COVID-19 trends from 2020 to 2024.
- Clean and preprocess the dataset.
- Perform exploratory data analysis (EDA).
- Analyze data using SQL queries.
- Build an interactive Power BI dashboard.
- Generate meaningful insights through visualizations.

---

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- MySQL
- Power BI
- Visual Studio Code

---

## Dataset

**Source:** Our World in Data (OWID)

**Dataset Name:** `owid-covid-data.csv`

### Dataset Information

- Date Range: 1 January 2020 – 12 August 2024
- Total Records: 429,435
- Countries Covered: 243

---

## Project Structure

```
COVID-19-Global-Data-Analysis/
│
├── data_cleaning.py
├── eda.py
├── sql_queries.sql
├── cleaned_covid_data.csv
├── latest_country_data.csv
├── COVID_Dashboard.pbix
├── dashboard.png
├── report.pdf
├── presentation.pptx
└── README.md
```

---

## Methodology

### Data Collection

The COVID-19 dataset was downloaded from Our World in Data (OWID).

### Data Cleaning

The following preprocessing steps were performed:

- Selected only the required columns.
- Removed records with missing continent values.
- Converted the date column to date format.
- Filled missing values where required.
- Removed duplicate records.
- Saved the cleaned dataset for further analysis.

### Exploratory Data Analysis

The cleaned dataset was analyzed to understand overall trends and patterns. The analysis included:

- Dataset overview
- Missing value analysis
- Country-wise analysis
- Continent-wise analysis
- Time series analysis
- Correlation analysis

### SQL Analysis

The cleaned data was imported into MySQL to perform analytical queries such as:

- Total number of records
- Top countries by confirmed cases
- Top countries by deaths
- Vaccination analysis
- Daily and yearly trends
- Continent-wise comparison

### Power BI Dashboard

An interactive dashboard was created in Power BI to visualize the data using:

- KPI Cards
- Line Charts
- Clustered Bar Charts
- Donut Chart
- Bubble Map
- Country Summary Table
- Date, Country, and Continent slicers

---

## Key Insights

- COVID-19 cases increased in multiple waves between 2020 and 2024.
- Some countries reported significantly higher numbers of confirmed cases and deaths than others.
- Vaccination coverage improved steadily after vaccine rollout.
- The dashboard enables users to compare countries and continents through interactive filtering.

---

## Dashboard

The Power BI dashboard provides an interactive view of COVID-19 statistics and allows users to filter data by date, country, and continent.

A screenshot of the dashboard is included in the repository as `dashboard.png`.

---

## Future Scope

This project can be extended by:

- Applying machine learning models to predict future case trends.
- Publishing the dashboard using Power BI Service.
- Integrating real-time data updates.
- Adding advanced analytical and forecasting features.

---

## References

- Our World in Data (OWID)
- Microsoft Power BI Documentation
- Pandas Documentation
- MySQL Documentation

---

## Author

**Akshita Choudhary**

B.Tech in Computer Science Engineering

Academic Data Analytics Project
