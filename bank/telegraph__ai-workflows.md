# AI workflows

# AI Workflows: A Practitioner's Blueprint

I build AI systems by following a repeatable pipeline that I have refined across many projects.  

**Data ingestion**  
I pull raw logs from Kafka topics and store them in a PostgreSQL table that holds roughly 10 million rows per day. I use Apache Spark to batch‑process the data and write the cleaned partitions to Parquet files on Amazon S3.  

**Preprocessing**  
In a Jupyter Notebook I load the Parquet files with pandas, dropping nulls and casting types. I spend about 40 % of my time here, applying a custom feature‑engineering script that creates 150 numeric and categorical features. I standardize numeric columns with scikit‑learn’s StandardScaler (mean = 0, std = 1) and encode categorical variables using target encoding.  

**Model selection**  
I experiment with three families of models: a gradient‑boosted tree (XGBoost), a shallow feed‑forward network (PyTorch), and a transformer‑based model (Hugging Face). For each, I set a fixed validation split of 20 % and use stratified sampling to preserve class distribution.  

**Training**  
My training environment is a Docker container on a 24‑core Intel Xeon server with 128 GB RAM and a single NVIDIA RTX 4090 GPU (24 GB VRAM). I run each epoch with a batch size of 128, learning rate of 3e‑4, and decay the rate by 0.1 every 5 epochs. I log metrics to Weights & Biases and track training time; a full 12‑epoch run typically takes 3.5 hours on the GPU.  

**Evaluation**  
After training, I compute ROC‑AUC, precision‑recall, and inference latency on a held‑out test set. I target a latency under 100 ms per request, which often forces me to choose a simpler model.  

**Deployment**  
I containerize the chosen model with Docker and orchestrate it on Kubernetes using a FastAPI service behind an NGINX ingress. The service scales horizontally; I set a minimum of two replicas and a maximum of ten based on CPU usage metrics from Prometheus.  

**Monitoring**  
I instrument the API with OpenTelemetry, exporting request latency, error rates, and model confidence scores to Grafana dashboards. Alerts trigger if latency exceeds 120 ms for more than five minutes.  

**Limitations**  
A concrete trade‑off I face is accuracy versus inference speed. Deep transformer models can improve ROC‑AUC by about 2 % but increase latency by roughly 50 ms per request, which may be unacceptable for real‑time applications. I must therefore balance model complexity against response time requirements.  

This workflow is deliberately modular, allowing me to swap components — such as replacing XGBoost with LightGBM — without rewriting the entire pipeline. It has proven reliable for a wide range of use cases and remains effective whenever the underlying data and compute resources are available.
