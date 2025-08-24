# Real-Time Feature Store Backend for ML Inference

This project implements a high-performance feature store backend to serve machine learning features in real-time for production inference. It is designed to minimize latency, reduce load on core databases, and ensure consistent feature freshness through scheduled data pipelines.

## Features

- **FastAPI** backend for low-latency feature serving (<100ms)
- **PostgreSQL** and **MongoDB** dual storage strategy
- **TTL caching** to reduce database load by up to 69%
- **Airflow** DAGs for batch refresh workflows
- **Prometheus + Grafana** monitoring for real-time metrics
- **Time-series validation** for feature consistency

## Tech Stack

- Python, FastAPI
- PostgreSQL, MongoDB
- Redis (TTL cache)
- Airflow, BigQuery
- Prometheus, Grafana

## Structure

```
real_time_feature_store/
├── app/                  # FastAPI app code
├── airflow_dags/         # DAG for scheduled refreshes
├── validation/           # Forecast validation logic
├── monitoring/           # Prometheus exporters/config
├── scripts/              # Run scripts
├── tests/                # Unit tests
└── config/               # Config files
```

## Setup

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Run Tests

```bash
pytest tests/
```

## Monitoring

Prometheus and Grafana can be spun up via docker-compose for metric visualization. All API requests, DB hits, and cache effectiveness are monitored.

