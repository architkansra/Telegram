# AI workflows

# Building a Reliable AI Workflow

I design AI workflows that turn raw data into actionable models using a repeatable pipeline. The process is broken into five concrete stages, each documented with the tools, numbers, and steps that keep the system running smoothly.

**1. Data Ingestion**  
I pull CSV files from an Amazon S3 bucket with the `boto3` library, then store them in a local `data/raw/` directory. A simple `rsync` command moves 2 million rows per run, and I verify the transfer with a checksum comparison that must match exactly.

**2. Preprocessing**  
Using Python 3.11 and the `pandas` library, I clean the data in a Jupyter notebook. I drop columns with more than 30 % missing values, fill remaining gaps with the median, and encode categorical fields with `OneHotEncoder`. The cleaned dataset, saved as `data/processed/clean.parquet`, occupies roughly 1.2 GB and can be loaded in under 12 seconds on my workstation.

**3. Model Training**  
I launch training on an NVIDIA RTX 4090 GPU using TensorFlow 2.15. The script runs for 5 hours, during which the GPU processes about 15 000 images per minute. I log metrics to TensorBoard, tracking loss and accuracy; the model typically reaches 0.94 validation accuracy after the full run.

**4. Evaluation & Packaging**  
After training, I run a separate script that evaluates the model on a held‑out set of 500 000 records. I compute precision, recall, and F1‑score, storing the results in a JSON file. To ensure reproducibility, I wrap the entire environment in a Docker container based on the `tensorflow/tensorflow:2.15.0-runtime` image, and I push the image to Docker Hub with a tag that includes the model version number.

**5. Deployment & Monitoring**  
The container is deployed to a Kubernetes cluster using a Helm chart that specifies a replica count of 3. I expose the model through a FastAPI endpoint, which handles an average of 200 requests per minute. Prometheus collects latency metrics; if the 95th‑percentile response time exceeds 250 ms, an alert triggers a redeployment.

**Limitation and Trade‑off**  
The main trade‑off is startup latency: building the Docker image and launching the pod adds roughly 30 seconds to each deployment. While this guarantees consistency across environments, it slows iterative testing, requiring me to balance the speed of experimentation against the reliability of a containerized setup.

Overall, the workflow remains effective regardless of when it is executed, because each step is defined by concrete tools, measurable quantities, and clear checkpoints. This structure lets me maintain a high‑quality AI pipeline without relying on transient trends or time‑bound references.
