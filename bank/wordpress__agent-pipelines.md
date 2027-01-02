# Agent pipelines

# Agent Pipelines for Automated Online‑Earning Systems

I have built and maintained agent pipelines that power an automated online‑earning platform. The pipeline moves data from acquisition to decision, trains models, serves predictions, and continuously refines the system. Below is the full workflow, with concrete tools, numbers, and a realistic limitation.

## Data Acquisition  
I pull transaction logs, user activity events, and market data from multiple sources.  
- **Sources:** REST APIs, webhooks, and a Kafka topic that ingests 250 000 records per day.  
- **Storage:** Raw data lands in an S3 bucket with a 30‑day retention policy.  
- **Ingestion tool:** Apache Airflow DAGs trigger a daily batch job that reads the Kafka stream and writes to a partitioned Parquet file in the data lake.  

## Pre‑processing  
I clean and engineer features before model training.  
- **Tool:** Python 3.9 with pandas and PySpark for distributed processing.  
- **Steps:**  
  1. Remove duplicate rows (average 2 % of records).  
  2. Impute missing values using median for numeric fields and most‑frequent category for categoricals.  
  3. Create time‑based aggregates (e.g., 5‑minute window sums) and categorical encodings (target encoding for user IDs).  
- **Output:** A cleaned dataset of 2.3 million rows stored in a PostgreSQL table, ready for training.  

## Model Training  
I train a gradient‑boosted decision tree model for conversion prediction.  
- **Framework:** XGBoost 1.5 with GPU acceleration.  
- **Hardware:** 4 NVIDIA V100 GPUs on a cloud instance.  
- **Configuration:**  
  - Batch size: 1024 rows.  
  - Learning rate: 0.03.  
  - Number of estimators: 500.  
  - Training time: ~5 hours per run.  
- **Validation:** 5‑fold cross‑validation; average validation MAE = 0.07, precision@10 = 92 %.  

## Containerization  
I package the trained model and inference code into a Docker image.  
- **Base image:** python:3.9‑slim.  
- **Dependencies:** xgboost, fastapi, uvicorn, prometheus‑client.  
- **Dockerfile excerpt:**  
  ```Dockerfile
  FROM python:3.9-slim
  RUN pip install xgboost fastapi uvicorn prometheus-client
  COPY model.pkl /app/
  COPY inference.py /app/
  WORKDIR /app
  EXPOSE 8000
  CMD ["uvicorn", "inference:app", "--host", "0.0.0.0", "--port", "8000"]
  ```  

## Deployment  
I deploy the container on a Kubernetes cluster to ensure scalability and reliability.  
- **K8s objects:** Deployment with 3 replicas, Service type LoadBalancer, Horizontal Pod Autoscaler based on CPU utilization (target 50 %).  
- **Rolling updates:** Use Helm chart versioning; each new image is tested in a staging namespace before promotion.  

## Monitoring & Observability  
I instrument the service with metrics and logs to catch issues early.  
- **Metrics:** Exported via Prometheus; key indicators include request latency (average 150 ms), request rate (500
