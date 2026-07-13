import pandas as pd

# Load the dataset
df = pd.read_csv("owid-covid-data.csv")

# Display basic information
print(df.head())
print("\nDataset Shape:", df.shape)
print("\nColumns:")
print(df.columns)
print("\nMissing Values:")
print(df.isnull().sum())

#keeping only columns needed
columns = [
    'continent',
    'location',
    'date',
    'population',
    'total_cases',
    'new_cases',
    'total_deaths',
    'new_deaths',
    'total_vaccinations'
]

df = df[columns]

#remove rows without a country

df = df[df['continent'].notna()]

#handle missing values
df = df.fillna(0)
#convert date
df['date'] = pd.to_datetime(df['date'])
#check for duplicates
print(df.duplicated().sum())
# Add the new summary/check code here
print("\nCleaned Dataset Info:")
print(df.info())

print("\nShape after cleaning:", df.shape)

print("\nDuplicate Rows:", df.duplicated().sum())

print("\nSummary Statistics:")
print(df.describe())

# Save cleaned dataset
df.to_csv("cleaned_covid_data.csv", index=False)

# Create latest country dataset
latest_df = (
    df.sort_values("date")
      .groupby("location")
      .tail(1)
)

latest_df.to_csv("latest_country_data.csv", index=False)
#smaller dataset for sql
# Create a smaller dataset for SQL (2020-2023)
sql_df = df[
    (df['date'] >= '2020-01-01') &
    (df['date'] <= '2023-12-31')
]

sql_df.to_csv("covid_sql_data.csv", index=False)

print("SQL dataset created successfully!")
print("\nFiles created successfully!")