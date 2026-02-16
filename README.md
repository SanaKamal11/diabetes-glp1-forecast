# Forecasting Diabetes Prevalence Under Alternative GLP-1 Adoption Scenarios (U.S. State-Level, 2022–2035)

## Overview

This project develops a state-level forecasting framework to estimate how future diabetes prevalence in the United States may evolve under alternative GLP-1 receptor agonist adoption trajectories.

GLP-1 drugs such as semaglutide (Ozempic, Wegovy) have rapidly expanded since 2018. This study evaluates how variation in adoption may influence long-term diabetes prevalence across U.S. states.

## Research Question

How would projected diabetes prevalence differ across U.S. states through 2035 under alternative GLP-1 adoption trajectories?

## Data Sources

- CDC Diabetes Atlas (county-level prevalence)
- CMS Medicare Part D Prescriber Data (GLP-1 utilization)
- CDC Social Vulnerability Index
- Urban vs Rural classification

## Methodology

We construct a state-year panel dataset covering 2004–2023.

We estimate a fixed-effects regression model:

diabetes_pct ~ diabetes_lag1 + claims_per_bene + svi_alt + urban_share + year + state fixed effects

Forecasts are generated iteratively through 2035 under two GLP-1 adoption scenarios:

- Low adoption
- High adoption

## Key Findings

Higher GLP-1 adoption is projected to reduce diabetes prevalence by approximately 0.2–0.5 percentage points by 2035 across most states.

States with faster GLP-1 adoption experience larger projected reductions.

## Outputs

outputs/

- national_forecast.png
- regional_forecast.png
- state_reductions_2035.csv
- forecast_state_2022_2035_with_covariates.csv

## Repository Structure

notebooks/
- data cleaning
- model estimation
- forecasting
- plotting

Diabetes_Data/
- raw and cleaned data

outputs/
- final forecasts and figures

## Reproducibility

Run notebooks in numerical order to reproduce all results.

## Author

Sana Kamal  
New York University  
Data Science Major
