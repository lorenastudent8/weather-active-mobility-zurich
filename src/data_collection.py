"""Download and validate the project data sources."""

from __future__ import annotations

import csv
import json
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

MOBILITY_URL_TEMPLATE = (
    "https://data.stadt-zuerich.ch/dataset/"
    "ted_taz_verkehrszaehlungen_werte_fussgaenger_velo/download/"
    "{year}_verkehrszaehlungen_werte_fussgaenger_velo.csv"
)

WEATHER_COORDINATES = {"latitude": 47.3769, "longitude": 8.5417}
WEATHER_PARAMETERS = (
    "temperature_2m",
    "precipitation",
    "wind_speed_10m",
)


def download(url: str, destination: Path) -> None:
    """Download a URL to a local file with bounded retries."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    last_error = None
    for attempt in range(4):
        try:
            request = Request(url, headers={"User-Agent": "weather-active-mobility-zurich/1.0"})
            with urlopen(request, timeout=300) as response:
                with destination.open("wb") as output:
                    while True:
                        chunk = response.read(1024 * 1024)
                        if not chunk:
                            break
                        output.write(chunk)
            return
        except Exception as error:
            last_error = error
            if attempt < 3:
                time.sleep(2 ** attempt)
    raise RuntimeError(f"Download failed after 4 attempts: {destination.name}") from last_error


def download_mobility(years: range = range(2024, 2026)) -> list[Path]:
    """Download the 15-minute mobility CSV for each requested year."""
    paths = []
    for year in years:
        destination = RAW_DATA_DIR / (
            f"{year}_verkehrszaehlungen_werte_fussgaenger_velo.csv"
        )
        download(MOBILITY_URL_TEMPLATE.format(year=year), destination)
        paths.append(destination)
    return paths


def download_weather(
    start_date: str = "2024-01-01",
    end_date: str = "2025-12-31",
) -> Path:
    """Download hourly historical weather data from Open-Meteo."""
    parameters = {
        **WEATHER_COORDINATES,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": ",".join(WEATHER_PARAMETERS),
        "timezone": "Europe/Zurich",
    }
    url = "https://archive-api.open-meteo.com/v1/archive?" + urlencode(parameters)
    destination = RAW_DATA_DIR / "weather_zurich_2024_2025.json"
    download(url, destination)
    return destination


def combine_mobility(paths: list[Path]) -> Path:
    """Combine annual mobility CSV files and validate the expected columns."""
    required_columns = {
        "FK_STANDORT",
        "DATUM",
        "VELO_IN",
        "VELO_OUT",
        "FUSS_IN",
        "FUSS_OUT",
        "OST",
        "NORD",
    }
    destination = RAW_DATA_DIR / "mobility_zurich_2024_2025_15min.csv"
    fieldnames = sorted(required_columns)
    row_count = 0

    with destination.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(output, fieldnames=fieldnames)
        writer.writeheader()

        for path in paths:
            with path.open("r", newline="", encoding="utf-8-sig") as source:
                reader = csv.DictReader(source)
                missing = required_columns.difference(reader.fieldnames or [])
                if missing:
                    raise ValueError(f"{path.name} is missing columns: {sorted(missing)}")

                for row in reader:
                    writer.writerow({column: row[column] for column in fieldnames})
                    row_count += 1

    print(f"Combined {row_count:,} mobility observations")
    return destination


def validate_mobility(path: Path) -> dict[str, int]:
    """Report basic structural and duplicate issues for mobility observations."""
    count_columns = ("VELO_IN", "VELO_OUT", "FUSS_IN", "FUSS_OUT")
    duplicate_keys = set()
    seen_keys = set()
    blank_count_columns = {column: 0 for column in count_columns}
    negative_counts = 0
    duplicate_count = 0
    row_count = 0

    with path.open("r", newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        for row in reader:
            row_count += 1
            key = (row["FK_STANDORT"], row["DATUM"])
            if key in seen_keys:
                duplicate_count += 1
                duplicate_keys.add(key)
            seen_keys.add(key)

            for column in count_columns:
                value = row[column].strip()
                if not value:
                    blank_count_columns[column] += 1
                    continue
                if float(value) < 0:
                    negative_counts += 1

    report = {
        "rows": row_count,
        "duplicate_rows": duplicate_count,
        "duplicate_keys": len(duplicate_keys),
        "negative_counts": negative_counts,
        **{f"blank_{column.lower()}": value for column, value in blank_count_columns.items()},
    }
    print(json.dumps(report, indent=2))
    return report


def weather_to_csv(source: Path) -> Path:
    """Convert the downloaded Open-Meteo hourly JSON into a CSV file."""
    with source.open("r", encoding="utf-8") as input_file:
        weather = json.load(input_file)

    hourly = weather["hourly"]
    destination = RAW_DATA_DIR / "weather_zurich_2024_2025_hourly.csv"
    with destination.open("w", newline="", encoding="utf-8") as output:
        writer = csv.DictWriter(
            output,
            fieldnames=["time", "temperature_2m", "precipitation", "wind_speed_10m"],
        )
        writer.writeheader()
        for index, timestamp in enumerate(hourly["time"]):
            writer.writerow(
                {
                    "time": timestamp,
                    "temperature_2m": hourly["temperature_2m"][index],
                    "precipitation": hourly["precipitation"][index],
                    "wind_speed_10m": hourly["wind_speed_10m"][index],
                }
            )

    print(f"Saved {len(hourly['time']):,} hourly weather observations")
    return destination


def main() -> None:
    mobility_paths = download_mobility()
    mobility_combined = combine_mobility(mobility_paths)
    validate_mobility(mobility_combined)
    weather_json = download_weather()
    weather_to_csv(weather_json)


if __name__ == "__main__":
    main()
