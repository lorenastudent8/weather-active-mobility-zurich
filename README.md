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

### City of Zurich – Traffic Counts

Bicycle and pedestrian traffic counts were retrieved
programmatically from the City of Zurich's open data portal
using Python.

The original observations are recorded at 15-minute intervals
and contain directional traffic counts, timestamps, station
identifiers and geographical coordinates.

| Year | Observations | Counting stations |
|---|---:|---:|
| 2024 | 918,210 | 27 |
| 2025 | 828,507 | 28 |
| Total | 1,746,717 | 29 unique stations |

Source: [City of Zurich – Automatic bicycle and pedestrian counts](https://data.stadt-zuerich.ch/dataset/ted_taz_verkehrszaehlungen_werte_fussgaenger_velo)

### City of Zurich – Counting Station Metadata

Additional station metadata were obtained from the
geographical data portal of the City of Zurich.

The dataset contains station names, geographical locations,
validity periods and station-specific correction factors.

All 29 observed counting stations were successfully matched
to the official metadata using their station identifiers.

Source: [City of Zurich – Counting station locations](https://data.stadt-zuerich.ch/dataset/geo_standorte_der_automatischen_fuss__und_velozaehlungen)

### Open-Meteo Historical Weather API

Historical weather data were retrieved through the
Open-Meteo API using Python.

| Weather variable | Unit |
|---|---|
| Air temperature at 2 metres | °C |
| Precipitation | mm |
| Wind speed at 10 metres | km/h |

The weather dataset contains 17,568 hourly observations,
including an additional buffer day for time zone conversion.

A common reference location in Zurich is used for all
counting stations.

Source: [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api)

## Data Pipeline

The analysis is organised into four Jupyter notebooks.

| Notebook | Main tasks | Status |
|---|---|---|
| 01_data_collection.ipynb | Data retrieval, initial validation and station metadata matching | Completed |
| 02_data_preparation.ipynb | Data cleaning, hourly aggregation, integration and database storage | Planned |
| 03_eda.ipynb | Descriptive statistics, visualisations and correlation analysis | Planned |
| 04_modelling.ipynb | Regression modelling, model evaluation and interpretation | Planned |

The prepared data will be stored in a SQLite database.
SQL queries will be executed from Python.

Changes in the number of observations during data preparation
and integration will be documented to ensure transparency.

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

Initial quality checks were conducted during data collection.

| Quality indicator | Result |
|---|---|
| Unique counting stations | 29 |
| Successfully matched station IDs | 29 of 29 |
| Missing station coordinates | 0 |
| Station IDs with inconsistent coordinates | 0 |
| Missing correction factors | 0 |
| Station-year combinations outside validity periods | 0 |
| Missing hourly weather timestamps | 0 |
| Duplicate weather timestamps | 0 |
| Missing weather measurements | 0 |

The initial assessment identified differences in measurement
coverage between counting stations.

Two pedestrian stations showed annual coverage above 99%
in both years. The third station, Dammweg, showed considerably
lower coverage, particularly in 2025.

Repeated local timestamps were identified during the autumn
daylight saving time transitions.

These findings will be considered during data preparation
and model specification.

Missing measurements will not automatically be interpreted
as zero traffic.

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

### Development Environment

- Python 3.14.2
- GitHub Codespaces
- Visual Studio Code
- Jupyter Notebook

Python dependencies and their versions are specified in
`requirements.txt`.

### Installation

Open the repository in GitHub Codespaces and install the
required packages from the project root.

```bash
python -m pip install -r requirements.txt
```

Verify the installation.

```bash
python -m pip check
```

### Data Collection

Traffic counts and historical weather data are retrieved
programmatically in `01_data_collection.ipynb`.

The additional counting station metadata must be provided
manually.

1. Open the [City of Zurich geographical data portal](https://www.stadt-zuerich.ch/geodaten/download/Standorte_der_automatischen_Fuss__und_Velozaehlungen?format=10008).
2. Select the complete dataset and CSV format.
3. Download the ZIP archive without extracting it.
4. Place the archive in `data/raw/`.

The original archive used in this project was downloaded
on 20 December 2026 and is named:

`station_metadata_2026-12-20.zip`

For exact reproduction, use the archived version included
in the project submission materials. Updated downloads may
differ from the original dataset and require an adjustment
of the filename in the notebook.

### Notebook Execution

Select the Python kernel and execute the notebook cells
in their original order, starting with
`01_data_collection.ipynb`.

The notebooks are designed to follow the numerical order
of the data pipeline.

### Data Storage

Raw and processed datasets are excluded from the public
GitHub repository.

Original datasets are preserved separately from processed
data. The datasets used for the final analysis will be
included in the Moodle submission materials.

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

### Completed

- Project concept and research question
- Repository and Python environment setup
- Collection of traffic and weather data
- Retrieval of counting station metadata
- Initial data quality assessment
- Validation of station identifiers and geographical coordinates

### Next Steps

- Data cleaning and hourly aggregation
- Integration of traffic and weather data
- Database implementation and SQL queries
- Exploratory data analysis
- Statistical analysis and regression modelling
- Model evaluation and interpretation
- Final presentation and project documentation

## Disclaimer

This project is conducted for educational purposes as part of the Data Analytics module at ZHAW School of Management and Law.