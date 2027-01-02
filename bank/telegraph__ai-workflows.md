# AI workflows

# Building Reliable AI Workflows

I have built dozens of AI pipelines for text classification, extraction, and summarization. My typical stack includes Python 3.11, the spaCy library for tokenization, Hugging Face Transformers for model inference, Apache Airflow for orchestration, Docker for containerization, and GitHub Actions for CI/CD. I store the code in a Git repository and tag each version with a semantic version number.

**Step 1 – Data ingestion**  
I pull raw text files from an S3 bucket using the boto3 client. Each bucket contains roughly 10,000 documents that together occupy about 2 TB of storage. A Python script lists objects, downloads them, and writes a manifest file for the next stage.

**Step 2 – Preprocessing**  
The script hands the manifest to a spaCy pipeline that performs sentence segmentation, lemmatization, and removal of stop‑words. I configure the pipeline to run in batch mode, processing 500 documents per batch, which keeps memory usage under 4 GB per worker. The output is a set of JSON files stored in a local filesystem.

**Step 3 – Model selection and training**  
I choose a model from the Hugging Face hub, such as “distilbert-base-uncased-finetuned-sst-2”. For training I use the 🤗 Trainer API with a GPU node that has a single NVIDIA A100. I set the batch size to 32 and train for 3 epochs, which typically takes about 45 minutes per epoch on this hardware. I log metrics to TensorBoard and save the best checkpoint based on validation F1 score.

**Step 4 – Evaluation**  
After training, I run the model on a held‑out test set of 1,000 documents. The resulting accuracy is 92.3 % and the F1 score is 0.91. I record these numbers in a CSV file that Airflow reads for later reporting.

**Step 5 – Deployment**  
I package the model and the preprocessing script into a Docker image. The image is pushed to a container registry and deployed on a Kubernetes cluster using a Deployment manifest that specifies a replica count of 3. Each pod runs an FastAPI endpoint that receives JSON payloads, applies the same spaCy preprocessing, and returns model predictions.

**Step 6 – Monitoring**  
I enable Prometheus to scrape metrics from the FastAPI pods, including request latency and error rate. A Grafana dashboard visualizes these metrics, and I set alerts for latency exceeding 250 ms or error rate above 1 %.

**Limitation**  
The main trade‑off is latency versus accuracy: using a larger model such as “bert-large-uncased” improves F1 by roughly 3 % but adds about 200 ms of latency per request, which can affect real‑time applications. I accept this compromise because the higher accuracy is critical for my use case.
