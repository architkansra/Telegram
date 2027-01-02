# Agent pipelines

# Agent Pipelines: Building a Reliable Workflow  

I design agent pipelines to automate end‑to‑end data‑driven tasks. Below is the workflow I follow, with concrete tools, numbers, and a realistic trade‑off.

## 1. Define Objectives and Metrics  
I start by writing a short specification that lists the business goal (e.g., “predict churn probability”) and the performance metrics (accuracy, F1‑score, latency). This keeps the pipeline focused and measurable.

## 2. Data Acquisition  
I pull raw records from three sources:  
- **API endpoint** (JSON) → 12,000 rows  
- **CSV dump** (weekly export) → 8,000 rows  
- **SQL query** (historical log) → 5,000 rows  

Total dataset size: **25,000 rows**. I store the combined file in an S3 bucket for versioned access.

## 3. Data Pre‑processing  
Using **Python 3.11** and **pandas**:  
- Drop columns with >5 % missing values (3 columns).  
- Fill remaining missing entries with the median for numeric fields and the mode for categorical fields.  
- Encode categorical variables with **One‑Hot** (resulting in 48 new columns).  
- Scale numeric features with **StandardScaler** (mean = 0, std = 1).  

After cleaning, the final training matrix contains **25,000 observations** and **51** features.

## 4. Train‑Validation Split  
I allocate **80 %** for training (**20,000 rows**) and **20 %** for validation (**5,000 rows**) using a stratified split on the target class to preserve class balance.

## 5. Model Selection and Training  
I experiment with two models:  
1. **XGBoost** (v1.7) – 500 trees, max depth = 6, learning rate = 0.01, subsample = 0.8, column sample = 0.8.  
2. **Logistic Regression** (L2 regularization, C = 1.0).  

Training parameters:  
- **Batch size**: 64  
- **Epochs**: 30 (XGBoost) / 100 (Logistic Regression)  
- **Early stopping**: patience = 5 (XGBoost)  

I run the training on a **NVIDIA RTX 3080** GPU; each XGBoost round takes ~12 seconds, total training time ≈ 10 minutes.

## 6. Evaluation  
On the validation set:  

| Model               | Accuracy | F1‑score | RMSE |
|---------------------|----------|----------|------|
| XGBoost             | 0.872    | 0.865    | 0.132|
| Logistic Regression | 0.841    | 0.832    | 0.158|

The XGBoost model meets the target F1‑score of 0.85, so I select it for deployment.

## 7. Containerization and Deployment  
I wrap the trained model with **Docker** (base image `python:3.11-slim`):  

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY model.pkl .
EX
