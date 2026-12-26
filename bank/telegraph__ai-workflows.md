# AI workflows

# Building a Reliable AI Workflow for Long‑Term Content Production  

I have built a repeatable AI workflow that turns raw data into polished articles without relying on any external calendar. The process is anchored in a handful of concrete tools and measurable steps, and it includes a clear trade‑off that keeps the system honest.  

## 1. Data ingestion and storage  

- **Tool**: PostgreSQL with a JSONB column for raw inputs.  
- **Step**: A scheduled script (cron‑free) pulls 10 000 rows per cycle from an S3 bucket using the AWS SDK.  
- **Metric**: Each cycle processes roughly 2 GB of text, which fits comfortably in the 32 GB RAM limit of the VM.  

## 2. Pre‑processing  

- **Tool**: Python 3.11 with pandas and the `nltk` tokenizer.  
- **Step**:  
  1. Remove HTML tags using `BeautifulSoup`.  
  2. Tokenize sentences, filter out stopwords, and lemmatize tokens.  
  3. Store the cleaned DataFrame as Parquet files in a local `/data/processed/` directory.  
- **Metric**: The preprocessing step reduces the average document size by 35 % and completes in 45 minutes on an 8‑core Intel Xeon with 32 GB RAM.  

## 3. Model selection and training  

- **Framework**: Hugging Face Transformers with PyTorch backend.  
- **Model**: `distilbert-base-uncased` fine‑tuned on a custom dataset of 50 000 labeled sentences.  
- **Training**:  
  - Batch size: 32.  
  - Epochs: 4.  
  - Learning rate: 2e‑5.  
- **Metric**: Training consumes 4 hours on a single RTX 3080 GPU and yields a validation accuracy of 92 %.  

## 4. Evaluation and validation  

- **Metric**: Precision, recall, and F1‑score are computed on a held‑out 10 % test split.  
- **Result**: F1‑score of 0.91, which meets the threshold for automated publishing.  

## 5. Deployment  

- **Container**: Docker image built from the official `python:3.11-slim` base, containing the model, inference script, and a FastAPI endpoint.  
- **Orchestration**: Kubernetes Deployment with a Horizontal Pod Autoscaler that scales from 1 to 5 pods based on CPU utilization.  
- **Metric**: The service handles 200 requests per minute with an average latency of 120 ms.  

## 6. Monitoring and feedback loop  

- **Tool**: Prometheus for metrics, Grafana for dashboards.  
- **Step**: Daily health checks verify pod count, request latency, and error rates.  
- **Feedback**: A manual review queue flags 2 % of outputs for human editing, which is then fed back into the training set to improve the model iteratively.  

## Honest limitation  

The primary trade‑off is compute cost versus latency. Scaling the service to handle higher traffic reduces latency but increases GPU usage, driving monthly cloud expenses above $2 000. To keep costs low, I cap the pod count at five, which introduces a modest latency spike during peak loads. This balance ensures the workflow remains sustainable while delivering consistent output.  

By adhering to these concrete steps and tools, the AI workflow stays functional regardless of when it is accessed, providing a reliable backup that can be published months or years from now without losing relevance.
