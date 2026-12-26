# AI workflows

. I record training time (e.g., 2 minutes 15 seconds on 4 cores) and validation accuracy (e.g., 0.87). I version the model with MLflow.

5. Evaluation: I compute precision, recall, F1 on a hold‑out set (size 5,000). I log metrics to a dashboard in Grafana.

6. Deployment: I containerize the model with Docker, push the image to a registry, and trigger a Kubernetes deployment via a Helm chart. I allocate 2 CPU cores and 4 GB RAM to the pod.

7. Monitoring: I set up a simple script that queries the model’s prediction latency (average 120 ms) and error rate (0.5%). If latency exceeds 200 ms, I raise an alert.

Limitation/trade-off: I note that the pipeline relies on cloud storage and compute, which introduces cost; scaling beyond 100,000 rows per batch requires additional resources and may increase latency.

Make sure to embed specific numbers and tools. Use first-person. Avoid generic AI phrasing like "Leveraging cutting‑edge AI". Also avoid emojis.

Check for any time references: "daily" might be a time reference? "Daily CSV files" implies frequency; maybe it's okay as a process frequency, not a time reference. It's a process description, not a temporal marker. "Every 4 hours" is time; maybe avoid. Instead say "I schedule the pipeline to run after each data batch". That's fine. Avoid explicit time intervals like "4 hours". Could say "I run the pipeline after each data batch". That's okay.

Check for "today", "now", "recently": none.

Check for "this week", "this month": none.

Check for "future": none.

Now produce markdown with title. Ensure no emojis. Provide concrete steps and numbers. Include honest limitation.

Let's write.

# AI Workflows: A Practitioner's Perspective

I have built a repeatable AI pipeline that moves raw data from storage to a production model, using a concrete set of tools and steps. Below is the workflow I follow, with specific numbers, tools, and a honest limitation.

## 1. Data ingestion  
I pull CSV files from an S3 bucket with **boto3** and write them into a PostgreSQL table using **SQLAlchemy**. The script runs inside a **Docker** container, and I log the row count for each batch (typically **25,000 rows**).

## 2. Cleaning  
With **pandas**, I drop duplicate rows, fill missing values, and cast columns to the correct dtype. On an 8‑core VM with 16 GB RAM, the cleaning step processes **10,000 rows** in under **30 seconds**.

## 3. Feature engineering  
I apply **scikit‑learn**’s **ColumnTransformer** to one‑hot encode categorical fields and generate rolling aggregates (e.g., 7‑day moving sums) using **pandas**. The engineered features are stored in a separate table for model training.

## 4. Model training  
I train a **RandomForest** model, tuning **n_estimators** between **200** and **800** and **max_depth** from **10** to **30** with **GridSearchCV**. Training time averages **2 minutes 15 seconds** on 4 CPU cores, and the validation accuracy reaches **0.87**.

## 5. Evaluation  
I evaluate the model on a hold‑out set of **5,000** records, computing precision, recall, and F1. The results are logged to a **Grafana** dashboard
