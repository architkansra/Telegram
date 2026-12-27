# Agent pipelines

# Building a Reliable Agent Pipeline for Online Earning Automation

I design agent pipelines that move data from raw offers to actionable earnings reports with minimal manual intervention. The system runs on a Linux server and is containerized with Docker, ensuring consistent execution across environments.

## Data Ingestion & Storage  
- **Source**: Webhooks from affiliate networks deliver JSON payloads.  
- **Tool**: A lightweight Python script using `requests` pulls the payloads and pushes them into a Redis queue (single‑node, 10 k messages per minute).  
- **Volume**: Average throughput is 3 k offers per hour, peaking at 7 k during promotional periods.  
- **Processing**: Each message is validated with a schema check (Python `pydantic`), then written to a PostgreSQL table (`offers_raw`) using `psycopg2`.  

## Pre‑processing & Feature Engineering  
- **Cleaning**: Remove duplicate `offer_id` entries (average 0.3 % duplicates).  
- **Transformation**: Convert timestamp fields to UTC, normalize monetary values, and create categorical encodings for `country` and `device_type`.  
- **Tool**: `pandas` DataFrames are persisted to a Parquet file (`offers_features.parquet`) stored on an NFS mount (250 GB).  

## Model Training & Evaluation  
- **Framework**: Scikit‑learn for baseline Gradient Boosting (XGBoost) and TensorFlow for deep learning models.  
- **Pipeline**: A `sklearn.pipeline.Pipeline` chains a `StandardScaler` with `XGBRegressor` (learning rate 0.01, max depth 6, 200 estimators).  
- **Training Split**: 80 % of historical data for training, 20 % for validation.  
- **Metrics**: Root Mean Squared Error (RMSE) and Mean Absolute Percentage Error (MAPE) are logged to Prometheus. Typical validation RMSE is 4.2 % of the target earnings value.  
- **Iterations**: I run a grid search over `max_depth` (4‑8) and `learning_rate` (0.001‑0.05) using `optuna` (10 trials, 5 min each).  

## Model Deployment  
- **Container**: A Docker image (≈350 MB) contains the trained model, a FastAPI inference server, and a `uvicorn` worker.  
- **Orchestration**: Kubernetes Deployment with 3 replicas, each exposing port 8000.  
- **Autoscaling**: Horizontal Pod Autoscaler triggers at CPU > 70 % or request latency > 50 ms.  
- **Latency**: Average inference time is 45 ms per offer, well within the 100 ms SLA.  

## Monitoring & Feedback Loop  
- **Metrics**: Prometheus collects request count, latency, and error rates; Grafana dashboards display real‑time trends.  
- **Alerting**: Alertmanager sends Slack notifications when error rate exceeds 0.5 % or latency spikes above 150 ms.  
- **Feedback**: Predicted earnings are compared against actual payouts (settled weekly). Discrepancies > 10 % trigger a retraining job that re‑ingests the latest 30 days of labeled data.  

## Human Workflow Integration  
- **Dashboard**: A simple React front‑end consumes the API, showing key KPIs: daily earnings, pipeline throughput, and model health.  
- **Alert Handling**: I review Slack alerts, verify data integrity, and manually adjust feature pipelines when new offer types appear.  

## Honest Limitation / Trade‑off  
The pipeline’s reliance on a fully labeled dataset creates a bottleneck: introducing a new affiliate network often requires manual labeling of several thousand offers before the model can be retrained, slowing rollout. To mitigate this, I accept a modest reduction in model accuracy (≈0.5 % RMSE increase) in exchange for faster adaptation to novel offers, balancing interpretability and time‑to‑value.  

---  

This pipeline delivers a repeatable, observable, and scalable process for converting raw affiliate offers into reliable earnings forecasts, ready to serve as a backup asset for any WordPress‑based online‑earning system.
