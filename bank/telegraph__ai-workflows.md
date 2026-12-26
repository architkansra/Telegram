# AI workflows

# Building Reliable AI Workflows

I design AI workflows that take raw data and turn it into a production‑ready model, using a repeatable pipeline that I can run whenever the system needs updating.

## Data ingestion  
I pull roughly 5 GB of log files each day from an S3 bucket using the AWS CLI. The files are renamed with a UUID and stored as Parquet, which preserves column types and reduces size by about 70 % compared to CSV.

## Storage and versioning  
All processed Parquet files are written to a dedicated S3 prefix and tracked with DVC. Each commit records the data hash, so I can reproduce exactly which version of the dataset produced a given model.

## Preprocessing  
I run a Python script that uses pandas for small batches and PySpark for larger ones. The script cleans missing values, normalizes timestamps to UTC, and extracts categorical features with one‑hot encoding. The output is a single Parquet file that feeds directly into the training step.

## Feature engineering  
I employ Featuretools to automatically generate interaction features from the cleaned dataset. The tool runs for about 12 minutes on a 4‑core VM and produces a feature matrix with 250 columns, which I validate with a quick correlation check before proceeding.

## Model training  
I experiment with XGBoost and a small PyTorch neural net. Hyperparameter tuning is done with Optuna, using 30 trials and a maximum depth limit of 6 for the tree model. Training on a single NVIDIA RTX 3080 takes roughly 45 minutes and yields a validation AUC of 0.89 for the XGBoost model.

## Containerization  
After training, I export the model artifact and its dependencies into a Docker image based on python:3.11‑slim. The Dockerfile installs the exact versions of xgboost, torch, and all required libraries, then sets the entrypoint to a Flask API that serves predictions on a /predict endpoint.

## CI/CD pipeline  
My code lives in a GitHub repository. A GitHub Actions workflow triggers on every push to the main branch. Steps include:  
1. Linting with flake8.  
2. Running unit tests with pytest.  
3. Building the Docker image and pushing it to Amazon ECR.  
4. Deploying the new image to a Kubernetes cluster using helm, which rolls out the service with zero downtime.

## Monitoring and drift detection  
I expose Prometheus metrics from the Flask service, including request latency and error rate. Every hour, a script queries the Evidently AI dashboard for data drift, comparing the current feature distribution to the training baseline. If the drift score exceeds 5 %, I automatically open a ticket to retrain the model.

## Retraining trigger  
When the validation AUC falls below 0.85 for two consecutive runs, I rerun the training script with the latest data, then redeploy the updated Docker image through the same CI/CD workflow.

## Limitation  
The trade‑off I accept is the cost of GPU compute for training; a single RTX 3080 session can consume a significant portion of my monthly budget, which may limit how often I can iterate on model improvements.
