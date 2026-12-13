<div align="center">

# Weather Data Platform

<p><strong>OPEN-METEO API · AWS S3 · PANDAS · PARQUET ETL</strong></p>

<img src="https://img.shields.io/badge/Python-1E293B?style=for-the-badge&logo=python&logoColor=60A5FA" alt="Python" />
<img src="https://img.shields.io/badge/AWS_S3-1E293B?style=for-the-badge&logo=amazons3&logoColor=60A5FA" alt="AWS S3" />
<img src="https://img.shields.io/badge/pandas-1E293B?style=for-the-badge&logo=pandas&logoColor=60A5FA" alt="pandas" />
<img src="https://img.shields.io/badge/Parquet-1E293B?style=for-the-badge&logo=apacheparquet&logoColor=60A5FA" alt="Parquet" />

</div>

---

## Overview

End-to-end weather data ingestion and processing pipeline that collects current weather observations for 10 US cities from the Open-Meteo API, lands raw JSON in Amazon S3, and transforms the latest snapshot into cleaned Parquet stored back in S3.

## Architecture

```mermaid
flowchart LR
    API["Open-Meteo API"] -->|"weather_api.py"| RawLocal["datasets/weather.json"]
    RawLocal -->|"s3_upload.py"| S3Raw["S3: raw/weather/*.json"]
    S3Raw -->|"s3_list.py / s3_read.py"| Inspect["List & Inspect"]
    S3Raw -->|"s3_download.py"| LocalDL["datasets/downloaded_weather.json"]
    S3Raw -->|"weather_etl.py"| ParquetLocal["datasets/weather.parquet"]
    ParquetLocal -->|"weather_etl.py"| S3Proc["S3: processed/weather/*.parquet"]
```

## Project Structure

```text
weather-data-platform/
├── .gitignore
├── README.md
├── requirements.txt
└── ingestion/
    ├── weather_api.py
    ├── s3_upload.py
    ├── s3_list.py
    ├── s3_read.py
    ├── s3_download.py
    └── weather_etl.py
```

## Setup

1. Create and activate a virtual environment, then install dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Configure AWS credentials (`aws configure` or environment variables) with read/write access to the `sumanth-weather-data` S3 bucket in `us-east-2`.

## Execution

Run all scripts from the repository root:

```bash
.venv/bin/python ingestion/weather_api.py
.venv/bin/python ingestion/s3_upload.py
.venv/bin/python ingestion/s3_list.py
.venv/bin/python ingestion/s3_read.py
.venv/bin/python ingestion/s3_download.py
.venv/bin/python ingestion/weather_etl.py
```

## Verified Results

- `ingestion/weather_api.py`: Collected `10` city weather records from Open-Meteo (`Houston`, `Dallas`, `New York`, `Chicago`, `Los Angeles`, `Seattle`, `Miami`, `Denver`, `Boston`, `Atlanta`) into `datasets/weather.json`.
- `ingestion/s3_upload.py`: Uploaded raw JSON to `s3://sumanth-weather-data/raw/weather/weather_20261213_235425_469001.json`.
- `ingestion/s3_list.py`: Listed `2` objects under `raw/weather/`.
- `ingestion/s3_read.py`: Loaded the latest raw S3 JSON into a Pandas DataFrame (`10` rows × `6` columns).
- `ingestion/s3_download.py`: Downloaded the latest raw S3 JSON to `datasets/downloaded_weather.json`.
- `ingestion/weather_etl.py`: Dropped nulls/duplicates, parsed `observation_time` and `ingested_at` as UTC datetimes, wrote `datasets/weather.parquet` (`10` records), and uploaded `processed/weather/weather_20261213_235425_469001.parquet` to S3.

---

<p align="center"><sub>Clean data · Clear logic · Reliable workflows</sub></p>
