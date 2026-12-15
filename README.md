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
    RawLocal -->|"s3_upload.py"| S3Raw["S3: raw/weather/year=YYYY/month=MM/day=DD/*.json"]
    S3Raw -->|"s3_list.py / s3_read.py"| Inspect["List & Inspect"]
    S3Raw -->|"s3_download.py"| LocalDL["datasets/downloaded_weather.json"]
    S3Raw -->|"weather_etl.py"| ParquetLocal["datasets/weather.parquet"]
    ParquetLocal -->|"weather_etl.py"| S3Proc["S3: processed/weather/year=YYYY/month=MM/day=DD/*.parquet"]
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

## Date-Based S3 Partitioning

Raw JSON and processed Parquet files are stored in Hive-style UTC date partitions:

```text
raw/weather/year=YYYY/month=MM/day=DD/weather_HHMMSS_microseconds.json
processed/weather/year=YYYY/month=MM/day=DD/weather_HHMMSS_microseconds.parquet
```

This layout enables **partition pruning**: analytics engines (such as Amazon Athena, Spark, or Trino) can filter on `year`, `month`, and `day` to scan only the relevant date folders rather than reading the entire bucket.

## Verified Results

- `ingestion/weather_api.py`: Collected `10` city weather records from Open-Meteo (`Houston`, `Dallas`, `New York`, `Chicago`, `Los Angeles`, `Seattle`, `Miami`, `Denver`, `Boston`, `Atlanta`) into `datasets/weather.json`.
- `ingestion/s3_upload.py`: Uploaded raw JSON to `s3://sumanth-weather-data/raw/weather/year=2026/month=12/day=15/weather_021345_131659.json`.
- `ingestion/s3_list.py`: Listed `4` objects under `raw/weather/`.
- `ingestion/s3_read.py`: Selected the latest raw S3 JSON by `LastModified` and loaded it into a Pandas DataFrame (`10` rows × `6` columns).
- `ingestion/s3_download.py`: Downloaded the latest raw S3 JSON to `datasets/downloaded_weather.json`.
- `ingestion/weather_etl.py`: Selected the latest raw S3 JSON by `LastModified`, dropped nulls/duplicates, parsed `observation_time` and `ingested_at` as UTC datetimes, wrote `datasets/weather.parquet` (`10` records), and uploaded `processed/weather/year=2026/month=12/day=15/weather_021345_131659.parquet` to S3.

---

<p align="center"><sub>Clean data · Clear logic · Reliable workflows</sub></p>
