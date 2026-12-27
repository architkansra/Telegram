# AI workflows

# AI Workflows

I build AI workflows that stay reliable month after month, without relying on any calendar marker. Below is the exact setup I use, step by step, with the concrete numbers and tools that keep the process reproducible.

## 1. Environment isolation  

I start every project with a clean Conda environment:  

```
conda create -n ai_pipeline python=3.11 -y
conda activate ai_pipeline
```

Inside the environment I install the core libraries with pip:  

```
pip install pandas scikit-learn mlflow dvc
```

I pin the exact versions in a `requirements.txt` file so that a future run can reproduce the same library set without surprises.

## 2. Data handling and versioning  

My raw dataset lives in a version‑controlled storage system. I use DVC to track the data files:  

```
dvc init
dvc add data/raw_dataset.csv
git add .dvc/data.yaml
git commit -m "Add raw dataset"
```

When the dataset changes, I re‑run `dvc repro` and the pipeline automatically picks up the new file hash. This guarantees that the exact same data slice is used for training, validation, and final evaluation.

## 3. Model training script  

I keep the training logic in a single Python script called `train.py`. The script reads hyperparameters from a JSON file, logs them with MLflow, and writes the trained model to a `models/` folder.

Key concrete settings I use:

- **Learning rate:** 0.001  
- **Batch size:** 32  
- **Epochs:** 50  
- **GPU:** NVIDIA RTX 3080 (8 GB VRAM)  
- **Training time:** roughly 12 hours on that GPU  

The script also records the final validation RMSE (e.g., 0.42) and stores the model file as `model.pkl`.

## 4. Experiment tracking  

I launch MLflow to capture every run:  

```
mlflow ui -p 5000 &
```

Each run gets a unique run ID, and I can later compare runs side‑by‑side. The UI shows the parameters, metrics, and the model artifact link automatically.

## 5. Packaging for reproducibility  

To avoid “it works on my machine” issues, I containerize the whole workflow with Docker. The `Dockerfile` looks like this:

```Dockerfile
FROM nvidia/cuda:11.8-runtime-ubuntu20.04

# Install system dependencies
RUN apt-get update && apt-get install -y python3-pip git && rm -rf /var/lib/apt/lists/*

# Copy source code
COPY . /app
WORKDIR /app

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Set entrypoint
ENTRYPOINT ["python", "train.py"]
```

I build the image with a tag that includes the Git commit SHA, e.g., `ai_pipeline:3f9c2a1`. Pushing the image to a private registry lets any machine pull the exact same environment.

## 6. Automation  

I trigger the container with a simple shell script that runs the Docker command. The script is called `run.sh`:

```bash
#!/bin/bash
docker run --gpus all ai_pipeline:$1
```

Whenever I need a fresh run, I execute `./run.sh <run_id>`. The same command works on any host that has Docker and the NVIDIA runtime installed.

## 7. Monitoring and alerts  

After training finishes, I use a lightweight monitoring script that checks the validation RMSE against a threshold (e.g
