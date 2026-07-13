CREATE DATABASE covid_analysis;
USE covid_analysis;
CREATE TABLE covid_data (
    continent VARCHAR(50),
    location VARCHAR(100),
    date DATE,
    population BIGINT,
    total_cases DOUBLE,
    new_cases DOUBLE,
    total_deaths DOUBLE,
    new_deaths DOUBLE,
    total_vaccinations DOUBLE

);
SELECT COUNT(*) FROM covid_data;
SELECT COUNT(DISTINCT location) AS countries
FROM covid_data;
SELECT MIN(date), MAX(date)
FROM covid_data;
describe covid_data