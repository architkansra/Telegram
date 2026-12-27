# Agent pipelines

# Designing a Robust Agent Pipeline for Continuous Learning  

I build a five‑stage pipeline that runs without interruption and can be reproduced on any machine.  

**1. Ingestion** – I query a PostgreSQL database with SQLAlchemy, pulling exactly 10,000 rows each execution. The connection string is stored in an environment variable, and the query is parameterized to avoid injection.  

**2. Preprocessing** – Using pandas I drop rows with missing values, fill remaining NaNs with the median, and one‑hot encode categorical columns. The cleaned DataFrame is serialized to TFRecord files and written to an S3 bucket using the boto3 client.  

**3. Training** – I launch a TensorFlow job via the `tf.keras` API. The configuration includes a batch size of 64, a learning rate of 0.001, and 50 epochs. The job runs inside a Docker container based on the `tensorflow:2.13.0-runtime` image, version 20.10.  

**4. Evaluation** – After training, I compute accuracy, precision, recall, and F1‑score on a held‑out 20 % validation split. Results are logged to an MLflow tracking server, which stores the model artifact and a JSON file with the metric values.  

**5. Deployment** – I export the trained model to a SavedModel format, then create a Docker image that bundles the model and a Flask API. The image is pushed to a private registry, and a Kubernetes Deployment manifest pulls the image, sets the replica count to 3, and exposes the service on port 80.  

**Concrete tools and numbers** – Python 3.11, pandas 2.2, NumPy 1.26, scikit‑learn 1.3, TensorFlow 2.13, MLflow 2.12, Docker 20.10, Kubernetes 1.27, PostgreSQL 15, S3 standard storage.  

**One honest limitation** – The pipeline adds latency because the training step can take up to 24 hours for the full dataset; I accept this delay to achieve higher model accuracy, trading speed for performance.  

This structure lets me iterate continuously, monitor metrics in real time, and roll back to a previous model version with a single command.
