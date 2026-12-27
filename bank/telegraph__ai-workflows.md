# AI workflows

# Building a Reliable AI Workflow

I have built dozens of production‑ready AI pipelines, and the process boils down to a handful of repeatable steps. Below is the exact workflow I use, with the tools, numbers, and decisions that keep the system stable month after month.

## 1. Define the objective and success metric  
I start by writing a one‑sentence statement of the problem (e.g., “predict churn probability”) and choose a single quantitative metric (AUC‑ROC, F1‑score, etc.). This keeps the team aligned and avoids scope creep.

## 2. Gather data  
I pull data from the source systems that already store it in a relational database. A typical extraction looks like:

- **Query**: `SELECT user_id, session_start, purchase_amount, signup_date FROM events`  
- **Volume**: ~200 GB of raw CSV files after export.  

I store the files in an object bucket (e.g., Amazon S3) for easy access from any machine.

## 3. Clean and preprocess  
Using Python and **pandas**, I:

- Drop rows with missing `user_id` (0.3 % of records).  
- Convert timestamps to UTC and extract day‑of‑week and hour features.  
- Cap `purchase_amount` at the 99th percentile (≈ $1,200) to reduce outlier impact.  

The cleaned dataset ends up at ~180 GB.

## 4. Feature engineering  
I create the following engineered columns:

| Feature | Method | Example value |
|---------|--------|---------------|
| `days_since_signup` | `signup_date` → current date | 45 |
| `is_weekend` | boolean from timestamp | True |
| `log_purchase` | natural log of `purchase_amount` | 6.8 |

These features are saved as a new Parquet file to preserve column types.

## 5. Split data  
I use a stratified split based on the target label to keep the class distribution identical:

- **Training**: 80 % of rows  
- **Validation**: 20 % of rows  

The split is performed with `sklearn.model_selection.train_test_split(stratify=y, test_size=0.2, random_state=42)`.

## 6. Choose a model  
For this tabular problem I start with a gradient‑boosted tree model (**XGBoost**). I configure:

- `max_depth=6`  
- `learning_rate=0.05`  
- `subsample=0.8`  
- `n_estimators=500`  

If the problem were image‑based, I would switch to a convolutional network in **PyTorch**.

## 7. Train  
I launch training on a single NVIDIA RTX 3080 GPU using **PyTorch Lightning**:

```bash
python train.py \
  --data_path s3://my-bucket/clean.parquet \
  --batch_size 128 \
  --max_epochs 15 \
  --gpus 1
```

Training finishes in ~3 hours. Checkpoint files are written to `./checkpoints/`.

## 8. Validate and tune  
I evaluate the validation set after each epoch and log metrics with **MLflow**:

- AUC‑ROC: 0.87  
- F1‑score: 0.79  

When the validation loss plateaus, I reduce the learning rate by 0.5 and continue for 5 more epochs. Hyperparameter search is limited to a single round to keep compute costs predictable.

## 9. Export the model  
After training, I export the final model to a portable format:

- **XGBoost**: `model.save_model('model.xgb')` (≈ 12 MB)  
- **ONNX**: `torch.onnx.export(..., output_file='model.onnx')` (≈ 9 MB)  

Both files are version‑controlled in Git.

## 10. Containerize  
I wrap the inference code in a Docker image:

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY
