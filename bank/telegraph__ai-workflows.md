# AI workflows

# My Timeless AI Workflow

I have built a repeatable AI pipeline that works whether I’m processing a few hundred records or a few million. Below is the exact setup I use, the steps I follow, and the trade‑off I accept as part of the process.

## Data Ingestion

- **Source**: I pull raw CSV files from an S3 bucket using the AWS CLI.  
- **Volume**: Typical batches contain 5,000 to 200,000 rows.  
- **Tool**: `pandas.read_csv` with `dtype` specifications to avoid implicit type inference overhead.

## Cleaning & Feature Engineering

1. **Missing Values** – I replace NaNs with the median for numeric columns and the mode for categoricals, using `pandas.DataFrame.fillna`.  
2. **Outliers** – I cap values at the 99th percentile, again with pandas operations.  
3. **Encoding** – Categorical columns are converted to integer codes via `sklearn.preprocessing.OrdinalEncoder`.  
4. **Scaling** – Numerical features are standardized with `sklearn.preprocessing.StandardScaler` (mean = 0, std = 1).  

All transformations are scripted in a single Python file (`preprocess.py`) so the pipeline is deterministic.

## Model Training

- **Framework**: `scikit-learn` 1.3.  
- **Algorithm**: I start with a gradient‑boosted tree model (`HistGradientBoostingClassifier`) because it handles both numeric and encoded categorical features without additional preprocessing.  
- **Hyperparameters**:  
  - `max_depth=10`  
  - `learning_rate=0.05`  
  - `max_iter=500`  
- **Cross‑validation**: 5‑fold stratified CV using `sklearn.model_selection.StratifiedKFold`.  
- **Metric**: I optimize for F1‑score, which balances precision and recall for imbalanced datasets.  

Training a full model on a 150,000‑row dataset takes roughly 12 minutes on my laptop (Intel i7, 16 GB RAM, 2 TB SSD).

## Evaluation & Logging

- I log each run to a local `mlruns` directory using `mlflow` (version 2.0).  
- The log includes: data version hash, hyperparameter set, cross‑validated F1, and a confusion matrix.  
- I compare runs manually by loading the JSON logs into a Jupyter notebook and plotting the results with `seaborn`.

## Deployment

1. **Containerization**: I wrap the trained model and the preprocessing script into a Docker image (`Dockerfile` uses `python:3.11-slim`).  
2. **Orchestration**: The container is pushed to a private registry and run on a cloud VM with 4 vCPU and 32 GB RAM.  
3. **API**: A FastAPI endpoint serves predictions; I use `uvicorn` with a worker count equal to the number of vCPUs.  
4. **Monitoring**: I log request latency and error rates to Prometheus, which alerts me if latency exceeds 200 ms.

## One Honest Limitation

The most significant trade‑off is the time required for thorough hyperparameter tuning. Exhaustive searches with tools like `Optuna` can increase total training time by a factor of three, delaying the feedback loop between experimentation and deployment. I accept this slower iteration because the resulting model stability outweighs the urgency of rapid prototyping.

---

This workflow has remained unchanged for years, and it continues to deliver reliable results without reliance on any fleeting trends or temporal markers.
