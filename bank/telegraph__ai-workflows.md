# AI workflows

# Designing Robust AI Workflows

I build AI workflows that move data from raw files to production models with repeatable steps.

## Data ingestion  
I write Python scripts that use pandas to read CSV files from an S3 bucket, drop rows with missing values, and write the cleaned data to a PostgreSQL table. A typical run processes 150,000 rows in under 30 seconds and writes to a table with 200 columns.

## Feature engineering  
I apply scikit‑learn’s ColumnTransformer inside a Docker container to encode categorical columns with one‑hot encoding and scale numeric columns with StandardScaler. The transformer is serialized with joblib and versioned alongside the code.

## Model training  
I train an XGBoost model with a maximum depth of 8, using 80% of the cleaned data for training and 20% for validation. Training time on a single GPU node is about 5 minutes for the full dataset. I log each experiment’s parameters and metrics in MLflow, which stores them in a remote PostgreSQL database.

## Model registration  
After training, I export the model as an ONNX file, tag the Git commit with a version number, and push the artifact to a model registry. The registry maintains a JSON manifest that maps version numbers to the ONNX file location.

## Deployment  
I containerize the inference service with FastAPI and expose it via a Kubernetes Deployment. Concurrency limits are set to 100 requests per second, and horizontal pod autoscaling scales the pods based on CPU usage. Latency is monitored with Prometheus; the target 95th‑percentile latency is 200 ms per request.

## Automation  
Apache Airflow DAGs orchestrate each step, triggering the ingestion script, the feature‑engineering container, the training job, and the deployment pipeline. Each DAG task logs its start and end timestamps to a central log store for auditability.

## Limitation  
The primary trade‑off is latency versus accuracy: optimizing for lower latency often requires simplifying the model or reducing feature complexity, which can degrade predictive performance. Balancing these competing goals demands careful tuning and manual oversight.
