# Agent pipelines

# Agent Pipelines

## Overview
I design agent pipelines that move data from raw sources through processing, model inference, and feedback. The pipeline is modular, allowing each stage to be swapped without disrupting the whole system.

## Data Ingestion
I pull structured logs from a Kafka topic using the `confluent_kafka` Python client. Each message contains a JSON payload of up to 5 KB. I configure the consumer to commit offsets every 5 seconds to balance latency and data loss risk.

## Pre‑processing
I run the raw payload through a preprocessing script that:
1. Validates schema with `pydantic`.
2. Normalizes text with spaCy, converting to lower case and lemmatizing.
3. Splits long documents into 500‑token chunks using a sliding window.

The script processes 3 000 records per minute on a 8‑core VM, using 2 GB of RAM.

## Feature Engineering
I generate embeddings with the `sentence‑transformers/all-MiniLM-L6-v2` model, producing 384‑dimensional vectors. I store the vectors in a FAISS index on a dedicated 4‑GPU node, enabling sub‑millisecond nearest‑neighbor queries.

## Model Training
I train a custom transformer using PyTorch Lightning on 4 NVIDIA A100 GPUs. Training uses a batch size of 64, a learning rate of 3e-5, and runs for 12 epochs. Validation loss drops from 0.68 to 0.45, and the F1 score on the held‑out set reaches 0.87.

## Inference Service
The trained model is exported to TorchScript and served via TorchServe behind an Nginx reverse proxy. I deploy the service in a Kubernetes pod with 2 CPU cores and 4 GB memory. Requests are batched to 32 samples per inference call, achieving an average latency of 180 ms and a throughput of 200 requests per second.

## Monitoring and Feedback
I instrument the pipeline with Prometheus metrics: ingestion rate, preprocessing time, inference latency, and error rate. Alerts trigger when error rate exceeds 0.5 % or latency exceeds 250 ms. Collected feedback is logged to a separate topic for periodic retraining cycles.

## Limitation
The main trade‑off is latency versus throughput; increasing batch size improves throughput but raises latency above 300 ms, which can affect real‑time user experience.
