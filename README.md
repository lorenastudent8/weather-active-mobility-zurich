# Weather and Active Mobility in Zurich

Data Analytics project at ZHAW School of Management and Law (HS26).

## Project Team

- Lorena Picca
- Linet Vadackel
- Veenaha Rajarathnam

## Project Objective

This project investigates how selected weather conditions are associated with bicycle and pedestrian traffic volumes in Zurich.

The analysis focuses on whether these relationships differ between cycling and walking.

## Research Question

**How are temperature, precipitation and wind speed associated with bicycle and pedestrian traffic volumes in Zurich, and how do these associations differ between the two modes of active mobility?**

## Study Design

- Location: City of Zurich
- Study period: 2024–2025
- Temporal resolution: hourly
- Transport modes: cycling and walking
- Study type: observational
- Main comparison: bicycle vs. pedestrian traffic

The project analyses statistical associations and does not make causal claims.

## Data Sources

### City of Zurich Open Data

Automatic bicycle and pedestrian traffic counts.

Relevant information includes:

- timestamps
- counting stations
- bicycle counts
- pedestrian counts
- station coordinates
- station metadata

The original mobility observations are recorded at 15-minute intervals and will be aggregated to hourly observations.

### Open-Meteo Historical Weather API

Hourly historical weather information for Zurich.

Main weather variables:

- temperature
- precipitation
- wind speed

## Planned Data Pipeline

1. Retrieve mobility and weather data programmatically
2. Validate data structure and completeness
3. Clean and prepare both data sources
4. Aggregate 15-minute mobility observations to hourly values
5. Align timestamps and time zones
6. Integrate mobility and weather data
7. Document unmatched and lost observations
8. Store prepared data in SQLite
9. Execute SQL queries from Python
10. Perform exploratory data analysis
11. Conduct correlation analysis
12. Estimate regression models
13. Compare cycling and walking
14. Evaluate model performance
15. Interpret results and limitations

## Analytical Approach

The analysis will include:

- descriptive statistics
- graphical exploratory data analysis
- non-graphical exploratory data analysis
- correlation analysis with p-values
- regression modelling
- weather × transport-mode comparisons
- model evaluation

Potential control variables include:

- hour of week
- month
- counting station
- transport mode

Model evaluation will use appropriate measures such as:

- R²
- RMSE
- MAE

A chronological validation approach is planned, using earlier observations for model estimation and later observations for evaluation where data coverage allows.

## Data Quality

The project will explicitly examine:

- missing values
- incomplete counting intervals
- duplicate observations
- counting-station coverage
- timestamp consistency
- daylight-saving-time transitions
- station validity periods
- documented correction factors
- observations lost during data integration

Missing observations will not automatically be interpreted as zero traffic.

## Repository Structure

```text
weather-active-mobility-zurich/
├── data/
│   ├── raw/
│   └── processed/
├── database/
├── notebooks/
│   ├── 01_data_collection.ipynb
│   ├── 02_data_preparation.ipynb
│   ├── 03_eda.ipynb
│   └── 04_modelling.ipynb
├── src/
├── docs/
│   └── ai_usage.md
├── presentation/
├── requirements.txt
├── .gitignore
└── README.md
```

## Reproducibility

Development environment:

- Python 3.14.2
- GitHub Codespaces
- Jupyter Notebook

Python dependencies and their versions are defined in `requirements.txt`.

Install the required packages using:

```bash
python -m pip install -r requirements.txt
```

Raw and processed datasets are excluded from the public GitHub repository.

The notebooks will document the steps required to retrieve, prepare and reproduce the analytical dataset.

## AI Usage

The use of AI tools during the project is documented in:

```text
docs/ai_usage.md
```

The documentation includes:

- AI tool used
- purpose of use
- generated support
- manual validation
- advantages
- limitations
- unsuccessful or incorrect AI-assisted attempts

## Current Status

Project concept completed.

Current implementation phase:

**Data collection and feasibility validation**

## Disclaimer

This project is conducted for educational purposes as part of the Data Analytics module at ZHAW School of Management and Law.