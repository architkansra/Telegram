# AI workflows

# AI Workflows

When I build an AI workflow, I treat each stage as a discrete component that can be swapped, versioned, and monitored. My typical pipeline looks like this:

1. **Data ingestion** – I pull raw CSV files from an S3 bucket using the `boto3` library. Each file averages 120 MB, and I verify integrity with a SHA‑256 checksum before loading.

2. **Pre‑processing** – In a Jupyter notebook I employ `pandas` to clean the data, converting categorical fields with `OrdinalEncoder` and handling missing values via median imputation. The notebook runs on a machine with 16 GB RAM; processing 150,000 rows takes roughly 45 seconds.

3. **Model training** – I use PyTorch 2.2 with a ResNet‑50 architecture. Training on an NVIDIA RTX 4090 takes about 12 minutes for 10 epochs with a batch size of 64 and a learning rate of 0.001. I log metrics to `MLflow` and checkpoint the model every epoch.

4. **Containerization** – I wrap the trained model and its inference script in a Docker image based on `python:3.11-slim`. The image size is 850 MB, and I push it to a private registry for deployment.

5. **Serving** – The container is orchestrated by Kubernetes, exposing the model through a FastAPI endpoint. I set a horizontal pod autoscaler that triggers at 70 % CPU utilization, allowing the service to scale from 1 to 5 pods. Latency measurements show 95 % of requests return under 200 ms.

6. **Monitoring and feedback** – I instrument the API with Prometheus, collecting request counts, error rates, and latency histograms. Alerts fire if error rate exceeds 0.5 % or if average latency surpasses 300 ms. Model drift is checked weekly by comparing feature distributions against a baseline stored in a separate S3 bucket.

7. **Iterative improvement** – When new data arrives, I rerun steps 1‑3, tag the new model version in `MLflow`, and trigger a canary deployment that routes 10 % of traffic to the updated model. Success is measured by a lift in validation accuracy of at least 0.3 % over the previous version.

**One honest limitation** – The trade‑off is that high‑precision models demand more GPU memory, which caps the maximum batch size and can increase inference latency. Reducing precision to FP16 improves throughput but may lower accuracy by up to 1.5 % on sensitive tasks. Balancing memory constraints with model fidelity is an ongoing decision in my workflow.
