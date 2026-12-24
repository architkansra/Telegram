# Agent pipelines

# Agent Pipelines for Automated Online‑Earning Systems  

I design agent pipelines that move data from raw ingestion to model serving while keeping the system reliable for months‑long storage.  

**Ingestion** – I pull daily CSV exports from the S3 bucket using the boto3 client and store them in a PostgreSQL table. Each file contains roughly 150 000 rows, and I verify row counts before proceeding.  

**Pre‑processing** – In a Docker container I run a Python script that uses pandas to clean missing values, cast types, and create feature columns. I encode categorical variables with category_encoders and scale numeric features using StandardScaler. The cleaned dataset is written back to a Parquet file in the lakehouse layer.  

**Training** – I launch a TensorFlow training job on a 4‑GPU node. The script reads the Parquet file, splits the data 80/20 into train and validation sets, and trains a gradient‑boosted tree model with XGBoost. I log hyperparameters and metrics to MLflow and keep the best model version in the model_registry.  

**Evaluation** – After training, I compute root‑mean‑square error on the validation set. A target RMSE of 0.08 is required for the earnings forecast to stay within acceptable bounds.  

**Registration & Deployment** – I promote the selected model version to the production stage in MLflow, then export it as a SavedModel. A FastAPI service, containerized with Docker, serves predictions through a Kubernetes Deployment. The service scales horizontally to handle up to 200 requests per second.  

**Monitoring & Feedback** – I expose Prometheus metrics for latency, error rate, and request volume. A nightly Airflow DAG checks that the model’s prediction distribution stays within a 0.02 KL‑divergence threshold; if it exceeds, I trigger a retraining pipeline.  

**Limitation** – The trade‑off is that the full‑pipeline automation adds a 5‑10 second latency per request, which can reduce the immediacy of earnings calculations. I mitigate this by caching recent predictions in a Redis store, accepting a slight increase in stale data risk for faster response times.
