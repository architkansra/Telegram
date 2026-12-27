# AI workflows

I start by defining a clear data ingestion pipeline. I pull raw logs from three S3 buckets, each averaging 200 GB per month, and store them in a Snowflake warehouse. Using Python scripts with Pandas, I clean the data, removing 2 % of corrupted rows, and then write the cleaned tables to Parquet files on an EFS volume. The whole ingestion step runs in under 15 minutes on a t3.large instance.  

Next, I orchestrate the model serving layer with Docker containers on an ECS cluster. I deploy a HuggingFace transformer model (BERT‑base) in a FastAPI wrapper, exposing a REST endpoint. The container image is 1.2 GB, and I set a CPU request of 512 MiB and a memory limit of 2 GiB. The cluster runs 12 tasks, each handling about 300 requests per minute, which translates to roughly 10 million inferences per month.  

To keep the pipeline reproducible, I version the code in a GitHub repository and use GitHub Actions for CI. The workflow builds the Docker image, runs unit tests, and pushes the image to ECR. I schedule the workflow to run automatically after each commit, which means the latest code is always in production without manual steps.  

Monitoring is handled by CloudWatch alarms. If the error rate exceeds 0.5 % or the latency exceeds 500 ms, I receive an SNS notification. The average latency per request is 120 ms, and the CPU utilization stays around 30 % during peak load.  

One limitation I accept is the cost of GPU instances for fine‑tuning; a single p3.2xlarge costs about $3 per hour, and I must balance the frequency of model updates against the budget. This trade‑off means I only retrain the model when the validation loss improves by more than 0.02, which slows the speed of improvement but keeps expenses predictable.  

The workflow is documented in a Confluence page, and I run a weekly checklist that verifies the health of the EFS backup, the integrity of the Parquet files, and the version tags of the Docker images. This routine ensures that, whenever the backup is triggered, the system can be restored within an hour using the stored snapshots.
