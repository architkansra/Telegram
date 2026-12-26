# AI workflows

# AI Workflows

I build end‑to‑end pipelines that turn raw data into deployed models. First, I pull data from a SQL warehouse into a Pandas DataFrame, cleaning missing values and standardizing formats. I typically process 2 million rows per run, which takes about 12 minutes on a 16‑core CPU.

Next, I split the data using an 80/20 stratifier, then train a gradient‑boosted tree model with XGBoost. I set max_depth 6, learning_rate 0.1, and run 200 boosting rounds. Each training job consumes roughly 8 GB of RAM and finishes in 35 minutes on a single GPU.

After training, I serialize the model with joblib and containerize it using Docker. The Dockerfile installs Python 3.11, the required libraries, and exposes port 8000. I push the image to a private registry and trigger a CI/CD pipeline that runs unit tests, linting, and a smoke test that calls the model with a sample payload.

I monitor the service with Prometheus, collecting latency metrics every minute. If the 95th‑percentile latency exceeds 200 ms, I alert the team via Slack and automatically roll back to the previous version.

The main trade‑off is accuracy versus latency; boosting the model to 98 % accuracy adds 150 ms to inference time, which may impact real‑time applications.
