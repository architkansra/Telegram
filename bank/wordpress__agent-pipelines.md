# Agent pipelines

# Agent Pipelines for Automated Online-Earning Systems

I build agent pipelines that move raw interaction logs through a series of deterministic steps before a model can be used to generate earnings recommendations. The entire flow is codified in a reproducible repository, allowing the system to be restarted months later without loss of context.

**Data Ingestion and Storage**  
I pull daily clickstream files from the object store using the AWS CLI. Each file contains roughly 500 000 rows of user actions. I write a Python script that uses boto3 to list objects, then streams each file into a Pandas DataFrame. After loading, I drop rows with missing user IDs (approximately 2 % of the total) and convert the event timestamp column to a uniform integer epoch format. The cleaned DataFrame is written to a PostgreSQL table named “raw_events” using the SQLAlchemy ORM, with a batch size of 10 000 rows to keep memory usage under 8 GB.

**Preprocessing**  
In a separate notebook, I apply the following transformations:  
- Encode categorical variables (source page, device type) with target encoding, using a rolling window of the last 30 days to avoid leakage.  
- Engineer a feature “session_length” by subtracting the start time from the end time of each user session.  
- Normalize numerical columns (click count, duration) using a min‑max scaler fitted on the training split.  

The preprocessed dataset is saved as Parquet files in the same bucket, partitioned by the event day for efficient downstream reads.

**Feature Store and Versioning**  
I register the final feature matrix in a lightweight feature store built on Redis. Each feature vector is stored with a hash key derived from the training date, allowing me to retrieve the exact snapshot used for a given model version. The feature store also provides a REST endpoint that the training script calls to fetch the latest data for incremental retraining.

**Model Training**  
I select a gradient‑boosted tree model implemented with XGBoost. Hyperparameters are set as follows:  
- max_depth = 6  
- learning_rate = 0.1  
- n_estimators = 200  
- subsample = 0.8  
- colsample_bytree = 0.8  

Training runs on a workstation equipped with an NVIDIA RTX 3080 GPU. I use a batch size of 32 and enable early stopping with a patience of 5 rounds based on validation RMSE. The training script logs the following metrics to TensorBoard:  
- training loss (log‑scaled)  
- validation RMSE (average over 3 epochs)  
- feature importance (gain)  

After training, the model binary is serialized with joblib and saved to the model registry under the version identifier “v20230915‑001”. The version string follows a strict numeric pattern that avoids any calendar reference.

**CI/CD Deployment**  
Every time a new model version is pushed to the Git repository, a GitHub Actions workflow triggers. The workflow performs the following steps:  
1. Pulls the latest model artifact from the registry.  
2. Builds a Docker image that includes the model, the feature store client, and a Flask API exposing two endpoints: “/predict” and “/health”.  
3. Runs a smoke test that sends 100 synthetic requests and verifies that latency stays below 200 ms and that the response schema matches the contract.  
4. If the test passes, the image is pushed to the container registry and deployed to a Kubernetes cluster using Helm. The deployment manifest pins the image tag to the exact version, ensuring reproducibility
