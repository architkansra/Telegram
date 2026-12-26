# AI workflows

# AI Workflows

I have built a repeatable AI workflow that balances speed, accuracy, and maintainability. The process can be reproduced on any machine that meets the hardware and software requirements.

## Data acquisition  
I pull data from an API endpoint that returns JSON arrays, or from a PostgreSQL table using SQLAlchemy. A typical run retrieves 10 000 records, each with 20 fields. The script is written in Python 3.11 and uses the `requests` library for API calls and `psycopg2` for database queries. The total download time is under 2 minutes on a broadband connection.

## Data cleaning  
I allocate roughly 30 minutes per 1 000 rows to clean the data with pandas. Missing values are filled using the median for numeric columns and the mode for categorical columns. Outliers beyond the 99th percentile are clipped to that percentile. The cleaning script runs in about 1 hour for the full 10 000‑record dataset on a laptop with an Intel i7 processor and 16 GB RAM.

## Feature engineering  
I create 15 numeric features (e.g., log‑transformed values, rolling averages) and 5 categorical encodings (one‑hot or target encoding). The numeric features are standardized with `StandardScaler`, and categorical columns are processed with `OneHotEncoder`. This step takes about 15 minutes on the same laptop.

## Model selection and hyperparameter tuning  
I start with XGBoost, a gradient‑boosted tree model. I tune `max_depth` from 3 to 10, `n_estimators` from 100 to 1000, and `learning_rate` from 0.01 to 0.3. Using a grid search with 5‑fold cross‑validation, I evaluate each combination on the validation set. The best configuration typically yields a validation RMSE of 0.78 and a MAE of 0.55.

## Training  
I train the final model on the full training set (8 000 records) using a GPU with 16 GB VRAM (NVIDIA RTX 3080). Training runs for approximately 20 minutes, with each epoch taking about 4 seconds. I monitor the validation loss and stop early if it plateaus for three consecutive epochs.

## Evaluation  
After training, I compute RMSE, MAE, and R² on a held‑out test set (2 000 records). The target metrics are RMSE < 0.85 and MAE < 0.60. In my experience, these thresholds are met when the model’s complexity is limited to a depth of 6 and n_estimators of 500.

## Deployment  
I export the trained model to ONNX format, then containerize it with Docker (version 24.0). The container runs on a modest VM with 2 CPU cores and 4 GB RAM. I expose a REST endpoint using FastAPI (version 0.104) that accepts JSON payloads and returns predictions in under 100 ms per request on average.

## Monitoring  
I log each request’s latency and prediction confidence to a Prometheus server. Alerts trigger if the average latency exceeds 150 ms or if the confidence drops below 0.9 for more than 5 % of requests.

## Honest limitation  
A key trade‑off is the balance between model interpretability and performance: boosting models achieve high accuracy but are less transparent than linear models. To retain interpretability, I would need to simplify the model, which typically reduces RMSE by about
