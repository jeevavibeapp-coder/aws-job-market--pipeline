# Job Market Data Pipeline

A data engineering pipeline that ingests live job market data from the Remotive API, lands it in a partitioned raw zone, and (in progress) transforms it through AWS Glue, orchestrates it with Airflow, and loads curated data into Snowflake.

## Architecture
Remotive API
|
v
Python Ingestion (retry logic, validation)
|
v
Raw Zone (S3-ready, Hive-partitioned by year/month/day)
|
v
[In Progress] AWS Glue (PySpark ETL)
|
v
[In Progress] Athena (query curated data)
|
v
[Planned] Apache Airflow (orchestration)
|
v
[Planned] Snowflake (warehouse load)

## Tech Stack

| Layer | Tool |
|---|---|
| Ingestion | Python, requests |
| Storage | AWS S3 (local filesystem for dev) |
| Transform | AWS Glue, PySpark |
| Query | AWS Athena |
| Orchestration | Apache Airflow |
| Warehouse | Snowflake |

## Current Status

**Week 1 — Ingestion (complete)**
- Remotive API client with exponential backoff retry
- Storage abstraction layer (local filesystem / S3, switchable via environment variable)
- Data validation gate (rejects empty API responses before saving)
- Multi-search-term ingestion (data engineer, cloud engineer, data analyst)
- Hive-style date partitioning (`year=/month=/day=`) for downstream Athena compatibility

**Week 2 — Glue + PySpark (not started)**

**Week 3 — Airflow orchestration (not started)**

**Week 4 — Snowflake integration (not started)**

## Design Decisions

- **Local-first development**: All ingestion logic is developed and tested locally before touching AWS, to avoid incurring cost during iteration and to keep the feedback loop fast.
- **Storage abstraction**: The pipeline can switch between local disk and S3 by changing one environment variable (`STORAGE_BACKEND`), with no code changes.
- **AWS Glue over EMR**: Glue's serverless model fits a single-pipeline portfolio project better than managing an EMR cluster.

## Setup

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running the ingestion pipeline

```bash
python src\ingestion\ingest_raw.py
```

## Author

Jeeva S