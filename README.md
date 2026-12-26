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

The project is organised into four Jupyter notebooks.

| Notebook | Main tasks | Status |
|---|---|---|
| 01_data_collection.ipynb | Data retrieval and initial quality assessment | Completed |
| 02_data_preparation.ipynb | Data cleaning, aggregation, integration, SQLite database and data export | Completed |
| [03_eda.ipynb](notebooks/03_eda.ipynb) | Exploratory analysis, visualisations, correlations and sensitivity checks | Completed |
| 04_modelling.ipynb | Regression modelling, model evaluation and interpretation | Planned |

### Data Preparation and Integration

We aggregated the original 15-minute traffic counts to hourly
observations and combined them with weather data and station
metadata.

| Processing stage | Observations |
|---|---:|
| Original traffic measurements | 1,746,717 |
| After daylight saving time adjustment | 1,746,333 |
| After removing incomplete hours | 1,746,252 |
| After hourly aggregation | 436,563 |
| After weather integration | 436,563 |
| After station metadata integration | 436,563 |
| Initial analytical sample | 314,910 |
| Final analytical sample | 280,118 |

Both data integrations achieved a matching rate of 100%.
No traffic observations were lost during the joins.

### Relational Database

The prepared data are stored in a SQLite database.

Database location: `database/active_mobility_zurich.db`

| Table | Records | Primary key |
|---|---:|---|
| stations | 29 | FK_STANDORT |
| weather_hourly | 17,544 | hour_utc |
| traffic_hourly | 436,563 | FK_STANDORT, hour_utc |

Foreign keys link hourly traffic observations to the
corresponding stations and weather records.

We executed SQL queries from Python and compared the results
with pandas calculations to verify data consistency.

## Analytical Approach

### Exploratory Data Analysis

We analysed 280,118 station-hours from 15 bicycle stations
and one pedestrian station. We used summary statistics,
plots and Pearson and Spearman correlations.

Temperature showed the strongest positive association with
traffic counts for both modes. Wind speed showed weak correlations.

We compared wet and dry hours using the 17,367 hours when
all 16 stations reported counts. We calculated the percentage
difference at each station and weighted bicycle stations equally.

| Mean hourly counts during wet hours compared with dry hours | Difference |
|---|---:|
| Bicycle stations | −23.4% |
| Cassiopeiasteg (pedestrians) | −47.1% |

Excluding flagged days or limiting extreme counts changed
these estimates only slightly. The choice of pedestrian site
had a larger influence.

### Planned Regression Modelling

We plan to examine how weather associations differ between
transport modes after accounting for location and time.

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

We assessed data quality during collection and preparation.

| Quality indicator | Result |
|---|---:|
| Unique counting stations | 29 |
| Successfully matched station IDs | 29 of 29 |
| Missing station coordinates | 0 |
| Missing correction factors | 0 |
| Station-year combinations outside validity periods | 0 |
| Missing weather measurements | 0 |
| Duplicate weather timestamps | 0 |
| Excluded observations during data cleaning | 465 |
| Observations lost during integration | 0 |
| Database foreign key violations | 0 |

### Station Selection

We initially selected stations with at least 95% measurement
coverage in both study years.

A subsequent analysis of unusually frequent zero counts
identified potential measurement problems at several
stations, particularly at Limmatquai and Tannenrauchstrasse.

We reassessed annual coverage by temporarily excluding
flagged measurement days.

| Transport mode | Available stations | Initial selection | Final selection |
|---|---:|---:|---:|
| Bicycle | 26 | 16 | 15 |
| Pedestrian | 3 | 2 | 1 |
| Total | 29 | 18 | 16 |

The final analytical sample contains 280,118 hourly
observations and 19,544,663 recorded passages.

The complete dataset remains available for supplementary
analyses.

### Limitations

Pedestrian traffic in the final sample is represented by
a single counting station at Cassiopeiasteg. This limits
the geographical interpretation of the results.

All counting stations share the same weather reference
location. Local weather conditions may vary across Zurich.

The recorded traffic volumes represent passages rather
than unique individuals.

In a separate comparison, we matched 5,830 hours from February
to September 2024. Wet-hour counts were 47.1% lower at Cassiopeiasteg
and 4.5% lower at Limmatquai. The average decrease across bicycle
stations was 27.3%. These results do not establish a citywide
difference between walking and cycling.

All six Pearson tests returned nominal p-values below 0.001.
Consecutive hours may be correlated, and stations share weather
observations. The standard tests may underestimate uncertainty.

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

Run the notebooks in numerical order using the Python
environment specified in `requirements.txt`.

1. Run `01_data_collection.ipynb` to retrieve and validate
   the original datasets. The station metadata ZIP archive
   must be available in `data/raw/`.
2. Run `02_data_preparation.ipynb` to prepare the data,
   create the SQLite database and export the analytical
   datasets.
3. Run `03_eda.ipynb` for exploratory analysis and sensitivity checks.
4. Use `04_modelling.ipynb` for statistical modelling
   and model evaluation.

Each notebook should be executed from the first cell
using a fresh kernel.

The data preparation notebook uses the files generated
by `01_data_collection.ipynb` and the manually downloaded
station metadata archive.

The exploratory data analysis notebook uses the prepared
datasets generated by `02_data_preparation.ipynb`.

### Prepared Datasets

The following files are generated in `data/processed/`.

| File | Observations | Purpose |
|---|---:|---|
| mobility_weather_main.parquet | 280,118 | Main analysis and modelling |
| mobility_weather_complete.parquet | 436,563 | Supplementary analyses and sensitivity checks |

Both datasets contain 27 variables. A detailed data dictionary
is provided in Section 9 of `02_data_preparation.ipynb`.

The main variables for subsequent analysis are:

| Variable | Purpose |
|---|---|
| traffic_count | Recorded hourly traffic volume |
| transport_mode | Bicycle or Pedestrian |
| temperature_2m | Air temperature in °C |
| precipitation | Hourly precipitation in mm |
| wind_speed_10m | Wind speed in km/h |
| has_precipitation | Indicator for precipitation |
| hour_of_week | Weekly traffic patterns |
| month | Seasonal patterns |
| FK_STANDORT | Counting station identifier |
| flagged_day | Identification of unusual measurement days |

### Data Storage

Raw data, processed datasets and the SQLite database are
stored separately from the source code.

The datasets used for the analysis will be included in
the project submission materials to support reproducibility.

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
- Traffic and weather data collection
- Station metadata collection and validation
- Data cleaning and hourly aggregation
- Time zone alignment and data integration
- Measurement quality assessment and station selection
- SQLite database implementation
- SQL queries and database validation
- Export and validation of prepared datasets
- Descriptive statistics and exploratory visualisations
- Pearson and Spearman correlations and Pearson significance tests
- Comparison of transport modes and sensitivity checks

### Next Steps

- Regression modelling
- Model evaluation and robustness checks
- Interpretation of model results and limitations
- Final project documentation
- Final presentation and video

## Disclaimer

This project is conducted for educational purposes as part of the Data Analytics module at ZHAW School of Management and Law.
