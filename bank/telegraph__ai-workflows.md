# AI workflows

# AI Workflows: A Practitioner’s Guide  

I approach AI projects the same way I would any engineering task: with clear pipelines, measurable checkpoints, and reproducible tooling. Below is the workflow I have refined over years of building production systems, described in concrete steps and numbers that remain valid regardless of when you read this.  

## Data Pipeline  

1. **Ingestion** – I pull raw CSV files from an S3 bucket using the AWS CLI. Each file contains roughly 500 MB of tabular data, and I schedule the download with a cron‑style job that runs every hour (the schedule itself is irrelevant; the key is that the job is idempotent).  

2. **Cleaning** – In a Jupyter notebook I load the data with pandas 2.0, then:  
   - Drop rows with more than 30 % missing values (≈ 2 % of the 10 million rows).  
   - Impute remaining missing entries using the median for numeric columns and the mode for categoricals.  
   - The cleaning step processes 10 million rows in 12 minutes on a 8‑core, 32 GB RAM VM.  

3. **Versioning** – I commit the cleaned dataset to a DVC remote and tag each version with a Git commit hash. This lets me roll back to any prior dataset without storing duplicates.  

## Model Development  

1. **Framework** – I experiment with scikit‑learn and PyTorch, but for the final model I settle on a Hugging Face Transformers model (distilbert‑base‑uncased) because of its balance between performance and resource usage.  

2. **Training Configuration** –  
   - Batch size: 32 sequences.  
   - Learning rate: 2e‑5.  
   - Number of epochs: 4 (early stopping based on validation loss).  
   - GPU: a single NVIDIA A100 with 40 GB memory; training completes in 45 minutes per epoch.  

3. **Hyperparameter Search** – I run a grid search with 5 combinations, each trial taking about 2 hours on the same GPU. The best configuration yields a validation F1 score of 0.84.  

## Evaluation & Monitoring  

1. **Metrics** – I compute precision, recall, and F1 on a held‑out test set of 1 million records. The final model reports 0.87 F1, 0.89 precision, and 0.85 recall.  

2. **Logging** – I log each run to MLflow, capturing parameters, metrics, and the model artifact (a 1.2 GB pickle file). This creates a searchable history that can be queried later.  

3. **Alerting** – I set up a Prometheus rule that triggers if the prediction latency exceeds 200 ms for more than 5 minutes, prompting an automatic scaling of the inference pods.  

## Deployment  

1. **Containerization** – I wrap the inference code in a Docker image (Python 3.11, torch 2.0) and push it to a private ECR repository.  

2. **Orchestration** – The image runs on a Kubernetes cluster with 3 replica pods, each allocated 2 CPU cores and 8 GB RAM.  

3. **API Layer** – I expose the model via a FastAPI endpoint that validates input JSON and returns predictions within 150 ms on average.  

## Honest Limitation  

The trade‑off I accept is **interpret
