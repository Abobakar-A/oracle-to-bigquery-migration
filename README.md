# Oracle to BigQuery Migration Pipeline

A practice data engineering project simulating a legacy Oracle database migration to Google BigQuery, using Python for extraction/loading and dbt for transformation.

## Overview

This project demonstrates a complete Extract-Load-Transform (ELT) pipeline:

Oracle Database (legacy source)
        -> extract (Python, batched)
CSV files (staging)
        -> load (Python, batched)
BigQuery raw dataset
        -> transform (dbt)
BigQuery staging + mart models

The source data is Oracle's official HR sample schema (employees, departments, jobs, locations, job history, countries, regions) - 107 employees across 6 related tables.

## Tech Stack

- Oracle Database Free 23ai - legacy source system, running in Docker
- Python (oracledb, google-cloud-bigquery) - extraction and loading scripts
- Google BigQuery - cloud data warehouse target
- dbt - SQL-based transformation layer
- Docker and Docker Compose - containerized environment
- Make - command shortcuts for common tasks

## Project Structure

extraction/          Python scripts to pull data from Oracle
loading/             Python scripts to load data into BigQuery
transformation/      dbt project (models/staging, models/marts)
oracle-source/       Reserved for source schema docs
tests/               Reserved for pipeline tests
docs/                Documentation
docker-compose.yml   Defines Oracle + Python services
Dockerfile           Python environment definition
Makefile             Shortcuts for common commands
requirements.txt     Python dependencies
.env.example         Template for required environment variables

## Key Design Decisions

- Batch processing: both extraction and loading process data in configurable batches (default 1000 rows), rather than loading entire tables into memory at once.
- Idempotency: extraction overwrites CSV files fresh each run; loading uses WRITE_TRUNCATE on the first batch and WRITE_APPEND on subsequent batches, so re-running the pipeline never creates duplicate data.
- Secrets management: credentials are never hardcoded. Oracle and BigQuery credentials are loaded from a local .env file (gitignored) and a BigQuery service account JSON key (also gitignored).
- dbt staging/marts pattern: raw tables are never queried directly by business logic. A staging layer provides clean, renamed views; mart models build on top of staging via ref().

## Setup

### Prerequisites
- Docker and Docker Compose
- A Google Cloud project with the BigQuery API enabled
- A BigQuery service account JSON key with BigQuery Data Editor and BigQuery Job User roles

### 1. Clone and configure

git clone <this-repo>
cd oracle-to-bigquery-migration
cp .env.example .env
# Edit .env with your actual Oracle password and BigQuery project/dataset

Place your BigQuery service account key at the project root as bigquery-credentials.json (gitignored).

### 2. Start Oracle

docker compose up -d
docker ps

### 3. Load the HR sample schema (one-time setup)

curl -LJO https://github.com/oracle-samples/db-sample-schemas/archive/refs/tags/v23.3.zip
unzip db-sample-schemas-23.3.zip
docker cp db-sample-schemas-23.3/human_resources oracle-free:/tmp/hr
docker exec -it oracle-free sqlplus system/<your_password>@FREEPDB1 @/tmp/hr/hr_create.sql
docker exec -it oracle-free sqlplus system/<your_password>@FREEPDB1 @/tmp/hr/hr_populate.sql

## Usage

make up          Start the Oracle container
make down        Stop the Oracle container
make extract     Extract all HR tables from Oracle to CSV
make load        Load CSV files into BigQuery
make dbt-run     Run all dbt models
make dbt-debug   Test the dbt/BigQuery connection
make shell       Open a shell inside the Python container

Typical full pipeline run:

make up
make extract
make load
make dbt-run

## Data Model

Staging layer (models/staging/): one model per raw source table, with clean column selection.

Mart layer (models/marts/):
- employees_full: employees joined with their job title, department, and full location (city, state, country)

## Status / Roadmap

- [x] Oracle source environment (Docker)
- [x] Batched extraction (Oracle -> CSV)
- [x] Batched loading (CSV -> BigQuery)
- [x] dbt staging models
- [x] dbt mart model (employees_full)
- [ ] dbt tests (data quality checks)
- [ ] Airflow orchestration
- [ ] Azure Key Vault for secrets management

## Notes

This project was built as a learning exercise to practice the core patterns of legacy-to-cloud data migration: extraction, batching, idempotent loading, and SQL-based transformation with dbt.
