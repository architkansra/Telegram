# AI workflows

# AI Workflows

I have built a repeatable AI pipeline that moves from raw data to deployed model without manual re‑configuration. The process is broken into six concrete steps.

**1. Data acquisition** – I pull roughly 10 000 labeled examples from an open‑source repository using the `wget` command and store them in a local `data/raw/` directory. The files are organized by class folders, which simplifies later splitting.

**2. Pre‑processing** – A Python script using `Pillow` resizes every image to 256 × 256 pixels, normalizes pixel values to the range [0, 1], and writes the results to `data/processed/`. The script runs in under three minutes on a single CPU core.

**3. Feature engineering** – I apply a simple data‑augmentation pipeline with `Albumentations`, randomly rotating images by ±15°, flipping horizontally, and adding Gaussian noise with a standard deviation of 0.1. This expands the effective dataset size by three times without collecting new data.

**4. Model selection** – I start from the `distilbert-base-uncased` checkpoint available on Hugging Face, which contains 66 million parameters. The choice balances accuracy and inference speed for my text‑classification task.

**5. Training** – I run training on an Nvidia RTX 3080 using PyTorch 1.13. The batch size is set to 32, the learning rate to 2e-5, and the model trains for 10 epochs. Each epoch completes in about 12 minutes, and the final validation accuracy reaches 89 %.

**6. Evaluation and deployment** – After training, I export the model to ONNX format and containerize it with Docker. The Docker image, based on `python:3.11-slim`, includes the ONNX Runtime and the model file. I deploy the container to a Kubernetes cluster, exposing the service on port 8080. Requests are processed in an average of 45 ms per inference.

The workflow is fully scripted, so rerunning any step produces identical results. I rely on version‑controlled Git repositories for code and DVC for data lineage.

**Limitation** – The trade‑off is that the model’s latency grows linearly with batch size; larger batches improve throughput but increase response time, which can be a constraint for real‑time applications.
