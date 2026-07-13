import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------------
# LOAD DATASET
# -------------------------------------

df = pd.read_csv("cleaned_covid_data.csv")
df['date'] = pd.to_datetime(df['date'])

print("="*60)
print("COVID-19 DATASET EXPLORATORY DATA ANALYSIS")
print("="*60)

# -------------------------------------
# BASIC INFORMATION
# -------------------------------------

print("\nDataset Shape")
print(df.shape)

print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

print("\nDuplicate Rows")
print(df.duplicated().sum())

print("\nSummary Statistics")
print(df.describe())

# -------------------------------------
# CREATE LATEST COUNTRY DATA
# -------------------------------------

latest = (
    df.sort_values("date")
      .groupby("location")
      .tail(1)
)

# =====================================
# TIME SERIES ANALYSIS
# =====================================

# 1 Global Daily Cases

daily_cases = df.groupby("date")["new_cases"].sum()

plt.figure(figsize=(12,6))
plt.plot(daily_cases.index, daily_cases.values)
plt.title("Global Daily New COVID-19 Cases")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.grid(True)
plt.tight_layout()
plt.show()

# -------------------------------------

# 2 Global Daily Deaths

daily_deaths = df.groupby("date")["new_deaths"].sum()

plt.figure(figsize=(12,6))
plt.plot(daily_deaths.index, daily_deaths.values)
plt.title("Global Daily COVID-19 Deaths")
plt.xlabel("Date")
plt.ylabel("New Deaths")
plt.grid(True)
plt.tight_layout()
plt.show()

# -------------------------------------

# 3 Global Vaccination Trend

daily_vaccinations = (
    df.groupby("date")["total_vaccinations"]
      .sum()
)

plt.figure(figsize=(12,6))
plt.plot(daily_vaccinations.index,
         daily_vaccinations.values)

plt.title("Global Vaccination Trend")
plt.xlabel("Date")
plt.ylabel("Total Vaccinations")
plt.grid(True)
plt.tight_layout()
plt.show()

# -------------------------------------

# 4 Monthly Cases

monthly_cases = (
    df.groupby(df["date"].dt.to_period("M"))
      ["new_cases"]
      .sum()
)

monthly_cases.index = monthly_cases.index.astype(str)

plt.figure(figsize=(13,6))
plt.plot(monthly_cases.index,
         monthly_cases.values)

plt.title("Monthly COVID-19 Cases")
plt.xlabel("Month")
plt.ylabel("Cases")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

# -------------------------------------

# 5 India Time Series

india = df[df["location"] == "India"]

plt.figure(figsize=(12,6))
plt.plot(india["date"],
         india["new_cases"])

plt.title("Daily COVID-19 Cases in India")
plt.xlabel("Date")
plt.ylabel("New Cases")
plt.grid(True)
plt.tight_layout()
plt.show()

# -------------------------------------

# 6 Cases vs Deaths

daily = (
    df.groupby("date")[["new_cases","new_deaths"]]
      .sum()
      .reset_index()
)

plt.figure(figsize=(12,6))

plt.plot(
    daily["date"],
    daily["new_cases"],
    label="New Cases"
)

plt.plot(
    daily["date"],
    daily["new_deaths"],
    label="New Deaths"
)

plt.title("Daily Cases vs Daily Deaths")
plt.xlabel("Date")
plt.ylabel("Count")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

# =====================================
# COUNTRY ANALYSIS
# =====================================

top_cases = (
    latest.sort_values(
        "total_cases",
        ascending=False
    ).head(10)
)

plt.figure(figsize=(10,6))
plt.bar(top_cases["location"],
        top_cases["total_cases"])

plt.title("Top 10 Countries by Total Cases")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------------------

top_deaths = (
    latest.sort_values(
        "total_deaths",
        ascending=False
    ).head(10)
)

plt.figure(figsize=(10,6))
plt.bar(top_deaths["location"],
        top_deaths["total_deaths"])

plt.title("Top 10 Countries by Total Deaths")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# -------------------------------------

top_vacc = (
    latest.sort_values(
        "total_vaccinations",
        ascending=False
    ).head(10)
)

plt.figure(figsize=(10,6))
plt.bar(top_vacc["location"],
        top_vacc["total_vaccinations"])

plt.title("Top 10 Countries by Vaccinations")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

# =====================================
# CONTINENT ANALYSIS
# =====================================

continent_cases = (
    latest.groupby("continent")
          ["total_cases"]
          .sum()
)

plt.figure(figsize=(8,6))
continent_cases.plot(kind="bar")
plt.title("Cases by Continent")
plt.ylabel("Cases")
plt.tight_layout()
plt.show()

# -------------------------------------

continent_deaths = (
    latest.groupby("continent")
          ["total_deaths"]
          .sum()
)

plt.figure(figsize=(8,6))
continent_deaths.plot(kind="bar")
plt.title("Deaths by Continent")
plt.ylabel("Deaths")
plt.tight_layout()
plt.show()

# =====================================
# DISTRIBUTION
# =====================================

plt.figure(figsize=(8,6))
plt.hist(df["new_cases"], bins=50)
plt.title("Distribution of Daily Cases")
plt.xlabel("New Cases")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# -------------------------------------

plt.figure(figsize=(8,6))
plt.hist(df["new_deaths"], bins=50)
plt.title("Distribution of Daily Deaths")
plt.xlabel("New Deaths")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# =====================================
# CORRELATION
# =====================================

corr = df[
    [
        "population",
        "total_cases",
        "total_deaths",
        "total_vaccinations"
    ]
].corr()

print("\nCorrelation Matrix")
print(corr)

# =====================================
# FEATURE ENGINEERING
# =====================================

df["death_rate"] = (
    df["total_deaths"] /
    df["total_cases"]
) * 100

df["vaccination_percentage"] = (
    df["total_vaccinations"] /
    df["population"]
) * 100

df = df.fillna(0)

print("\nTop 10 Countries by Death Rate")

death_rate = (
    latest.sort_values(
        "total_deaths",
        ascending=False
    )
)

print(
    death_rate[
        [
            "location",
            "total_cases",
            "total_deaths"
        ]
    ].head(10)
)

print("\nEDA COMPLETED SUCCESSFULLY")