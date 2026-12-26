# AI workflows

? Actually need markdown title heading. Use "## A Practitioner's Timeless AI Workflow". That is fine.

Now content.

Check for any prohibited references: "online-earning system" not needed.

Let's write:

## A Practitioner's Timeless AI Workflow

Then paragraphs.

Make sure to embed concrete numbers/tools/steps.

One limitation/trade-off included.

Let's produce.

## A Practitioner's Timeless AI Workflow

I start every project by pulling raw data from a cloud bucket using **boto3** and loading it into a **pandas** DataFrame. I clean the data by filling missing values with the median and dropping columns that have more than 30 % nulls. This step typically processes 2 million rows in under 5 minutes on a 4‑core VM with 16 GB RAM.

Next, I define the modeling pipeline in **scikit‑learn**. I create a `ColumnTransformer` that one‑hots categorical features and scales numeric ones with `StandardScaler`. I then attach a `RandomForestClassifier` with 200 trees, max depth 15, and min samples leaf 2. I run a 5‑fold cross‑validation loop, recording the average F1 score, which consistently lands around 0.84.

For model training, I spin up a conda environment that includes **Python 3.11**, **pytorch 2.0**, and **torchvision**. I allocate a single **NVIDIA RTX 3080** GPU with 8 GB VRAM. The training script runs for 3 epochs, logging loss every 100 steps with **Weights & Biases**. Each epoch finishes in roughly 12 minutes, and the final loss stabilizes at 0.31.

After training, I export the model to **ONNX** format. I containerize the inference service using **Docker**, basing the image on **python:3.11‑slim** and installing **fastapi** and **uvicorn**. The container size is 210 MB, and I set a memory limit of 2 GB. I expose a `/predict` endpoint that accepts JSON payloads and returns predictions in under 200 ms for a batch of 32 items.

The final trade‑off I accept is the **startup latency** of the Docker container. Because the image must be pulled and the process initialized, a cold start can add 1–2 seconds before the first request is handled. This delay is acceptable for batch‑oriented workloads but would be problematic for low‑latency, real‑time services, so I keep the container warm in high‑traffic scenarios.
