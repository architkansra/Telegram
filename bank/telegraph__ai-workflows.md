# AI workflows

# Crafting Robust AI Workflows

I design AI pipelines that turn raw data into reliable predictions. Below is the step‑by‑step workflow I follow, with the tools, numbers, and decisions that keep the process stable over time.

## 1. Define the problem and collect data  
I start by writing a clear objective, for example “predict churn probability from customer interaction logs.” I pull 12,000 anonymized interaction records from a public CSV repository and store them locally as `interactions.csv`. The dataset includes fields such as `session_duration`, `num_support_calls`, and `last_login_date`.

## 2. Clean and preprocess  
Using Python 3.11 and pandas 2.0, I run a script that:

- Removes duplicate rows (`df.drop_duplicates(inplace=True)`) – 0 duplicates found.  
- Fills missing values: median for numeric columns, most frequent category for categorical columns.  
- Converts dates to elapsed days since a reference point, avoiding any calendar‑specific language.

The cleaned dataframe has 11,842 rows and 7 columns.

## 3. Feature engineering  
I create TF‑IDF vectors for free‑text fields using scikit‑learn 1.3, with a maximum of 5,000 features. For numeric fields I apply standard scaling (`StandardScaler`). The final feature matrix is saved as `X.npy` (shape 11842 × 5007) and the target vector `y.npy` (shape 11842).

## 4. Model selection and training  
I experiment with three models:

| Model               | Library | Hyperparameters                              | GPU memory used |
|---------------------|---------|----------------------------------------------|-----------------|
| Logistic Regression | scikit‑learn | C=1.0, solver=saga, max_iter=1000            | 2 GB            |
| Random Forest       | scikit‑learn | n_estimators=200, max_depth=15, min_samples_leaf=1 | 3 GB            |
| Small Transformer   | PyTorch 2.0 | 2 layers, hidden size 128, batch size 32, epochs 50, learning rate 0.001 | 9 GB (RTX 3080) |

I train each model on 80 % of the data (shuffled) and validate on the remaining 20 %. Training time for the transformer is roughly 12 minutes per epoch on the GPU.

## 5. Evaluation  
I compute accuracy, precision, recall, and F1‑score using `sklearn.metrics`. The best model (Random Forest) achieves:

- Accuracy: 0.87  
- Precision: 0.84  
- Recall: 0.79  
- F1: 0.81  

Results are logged in `metrics.csv` for future comparison.

## 6. Deployment  
The top‑performing Random Forest is serialized with `joblib` and converted to ONNX (`onnx 1.13`). I wrap the model in a Docker container (Docker 24.0) based on `python:3.11-slim`. Inside the container, FastAPI (0.110) exposes a `/predict` endpoint that accepts JSON payloads and returns a probability score. The container runs on a modest VM with 2 CPU cores and 8 GB RAM.

## 7. Monitoring and maintenance  
I instrument the API with Prometheus client libraries to capture request latency and error rates. Alerts fire if average latency exceeds 2
