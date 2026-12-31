# AI workflows

# AI Workflows: A Practitioner’s Guide

I build AI pipelines that move from raw data to deployed models without relying on any temporal markers. My typical workflow starts with a **data ingestion** step using **Apache Kafka** to capture streaming events. I route the streams into **Amazon S3** buckets where raw files are stored in Parquet format; a typical batch contains **10,000 to 100,000 records**.

The next phase is **data cleaning**. I employ **Python 3.11** with **pandas** and **dask** to handle larger-than‑memory datasets. I normalize missing values, convert categorical columns using **category_encoders**, and enforce type constraints. After cleaning, I run a **validation suite** that checks row counts, column cardinality, and schema compliance; any deviation aborts the pipeline and logs the error.

Feature engineering follows. I create lag features, rolling statistics, and text embeddings. For tabular data, I use **scikit‑learn’s** `Pipeline` and `ColumnTransformer` to chain transformations. For image data, I leverage **TensorFlow 2.x** with **tf.keras** and apply **ImageDataGenerator** for augmentation. I typically generate **50–150 engineered columns** per model.

Model training is performed in a **Docker** container that includes **PyTorch 2.0**, **scikit‑learn**, and **XGBoost**. I split the data using **StratifiedKFold** with **5 folds**, ensuring each fold maintains class distribution. I log hyperparameter configurations with **MLflow** and track experiments in the UI. A typical training run consumes **4–6 CPU cores** and finishes within **30–45 minutes** for a medium‑sized dataset.

Once a model meets my performance threshold (e.g., **ROC‑AUC > 0.87**), I export it as a **ONNX** file. Deployment is handled via **FastAPI** served behind **NGINX** on a **Kubernetes** cluster. I configure horizontal pod autoscaler based on **CPU utilization** metrics, ensuring the service can handle **up to 5,000 requests per second** with latency under **150 ms**.

Monitoring completes the loop. I instrument the service with **Prometheus** and visualize key metrics in **Grafana**. Alerts trigger when **error rate** exceeds **0.5 %** or when **prediction drift** exceeds a **KL divergence** threshold of **0.2**. When drift is detected, I initiate a **re‑training job** using the latest data, which requires **additional compute budget** and may temporarily increase costs.

**Limitation and trade‑off**: The most honest constraint I face is the balance between **model latency** and **accuracy**. I can deploy a lightweight model that serves requests in under **50 ms**, but its predictive power drops by roughly **3–5 %** on the validation metric. Conversely, a more complex ensemble improves accuracy by **2–4 %**, yet pushes latency above **200 ms**, risking user experience degradation. I must decide which metric carries higher business value and allocate resources accordingly.
