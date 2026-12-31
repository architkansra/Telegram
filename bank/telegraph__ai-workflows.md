# AI workflows

# Building a Reliable AI Workflow: A Practitioner's Guide

I start by gathering data from public APIs and CSV exports, using **Scrapy** to pull roughly **50,000 records** in a single run. After the download, I load the files into a **pandas** DataFrame and keep only the rows where the target column is present, ending up with about **45,000 clean records**.

Next, I clean the data: I drop rows with missing values, convert categorical columns to numeric codes with **category_encoders**, and scale continuous features using **StandardScaler**. This preprocessing step reduces the dataset size by roughly **10 %** while preserving most of the signal.

For feature engineering, I create interaction terms and lagged variables using **sklearn's ColumnTransformer**, resulting in a final feature set of **120 columns**. I then split the data with **StratifiedKFold**, keeping each fold balanced across classes.

Model selection follows a quick benchmark: I train a **logistic regression** baseline (AUC = 0.81), a **random forest** (AUC = 0.84), and an **XGBoost** model (AUC = 0.87). The XGBoost model wins, so I lock it in for production.

Training the XGBoost model on a single **NVIDIA RTX 3080** GPU takes about **30 minutes** for the full dataset. After training, I serialize the model with **joblib** and embed it in a **Docker** image that also contains the preprocessing pipeline.

Deployment is straightforward: I push the Docker image to a private registry, then launch it on an **AWS EC2 t3.medium** instance. The service handles approximately **200 requests per second**, with an average prediction latency of **120 ms**.

Monitoring is built in with **Prometheus** for metrics and **Grafana** dashboards. I log prediction latency and error rates, and I run **Evidently AI** checks daily to detect data drift. If latency exceeds **200 ms** or drift is detected, an automated alert triggers a redeployment.

**Limitation and trade‑off:** The main trade‑off is reduced model interpretability; the XGBoost model delivers high accuracy but offers less transparent feature contributions, making it harder to explain predictions to non‑technical stakeholders.
