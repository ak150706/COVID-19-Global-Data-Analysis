#total records
SELECT COUNT(*) AS Total_Records
FROM covid_data;
#total countries
SELECT COUNT(DISTINCT location) AS Total_Countries
FROM covid_data;
#date range
SELECT MIN(date) AS Start_Date,
       MAX(date) AS End_Date
FROM covid_data;
#top 10 countries by total cases
SELECT location,
       MAX(total_cases) AS Total_Cases
FROM covid_data
GROUP BY location
ORDER BY Total_Cases DESC
LIMIT 10;
#top 10 countries by total death
SELECT location,
       MAX(total_deaths) AS Total_Deaths
FROM covid_data
GROUP BY location
ORDER BY Total_Deaths DESC
LIMIT 10;
#top 10 countries by vaccinations
SELECT location,
       MAX(total_vaccinations) AS Total_Vaccinations
FROM covid_data
GROUP BY location
ORDER BY Total_Vaccinations DESC
LIMIT 10;
#continenet wise total cases
SELECT continent,
       MAX(total_cases) AS Total_Cases
FROM covid_data
GROUP BY continent;
#continent wise total deaths
SELECT continent,
       MAX(total_deaths) AS Total_Deaths
FROM covid_data
GROUP BY continent;
#daily global cases
SELECT date,
       SUM(new_cases) AS Daily_Cases
FROM covid_data
GROUP BY date
ORDER BY date;
#daily global deaths
SELECT date,
       SUM(new_deaths) AS Daily_Deaths
FROM covid_data
GROUP BY date
ORDER BY date;
#year wise cases
SELECT YEAR(date) AS Year,
       SUM(new_cases) AS Total_Cases
FROM covid_data
GROUP BY YEAR(date)
ORDER BY Year;
#year wise deaths
SELECT YEAR(date) AS Year,
       SUM(new_deaths) AS Total_Deaths
FROM covid_data
GROUP BY YEAR(date)
ORDER BY Year;
#highest daily cases
SELECT date,
       SUM(new_cases) AS Daily_Cases
FROM covid_data
GROUP BY date
ORDER BY Daily_Cases DESC
LIMIT 10;
#highest daily deaths
SELECT date,
       SUM(new_deaths) AS Daily_Deaths
FROM covid_data
GROUP BY date
ORDER BY Daily_Deaths DESC
LIMIT 10;
#vaccination percentage by country
SELECT location,
       ROUND(MAX(total_vaccinations) / MAX(population) * 100, 2) AS Vaccination_Percentage
FROM covid_data
GROUP BY location
ORDER BY Vaccination_Percentage DESC;
#death rate by country
SELECT location,
       ROUND(MAX(total_deaths) / MAX(total_cases) * 100, 2) AS Death_Rate
FROM covid_data
WHERE total_cases > 0
GROUP BY location
ORDER BY Death_Rate DESC;
#average daily cases by country
SELECT location,
       ROUND(AVG(new_cases), 2) AS Avg_Daily_Cases
FROM covid_data
GROUP BY location
ORDER BY Avg_Daily_Cases DESC
LIMIT 10;
#average daily deaths by country
SELECT location,
       ROUND(AVG(new_deaths), 2) AS Avg_Daily_Deaths
FROM covid_data
GROUP BY location
ORDER BY Avg_Daily_Deaths DESC
LIMIT 10;
#total cases by year
SELECT YEAR(date) AS Year,
       MAX(total_cases) AS Total_Cases
FROM covid_data
GROUP BY YEAR(date)
ORDER BY Year;
#total deaths by year
SELECT YEAR(date) AS Year,
       MAX(total_deaths) AS Total_Deaths
FROM covid_data
GROUP BY YEAR(date)
ORDER BY Year;
