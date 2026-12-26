# AI workflows

.

4. Model serving: containerize the model with FastAPI, expose /predict endpoint, configure gunicorn workers (4). Use Docker Compose to orchestrate the service.

5. Monitoring: log prediction latency (average 120 ms) and error rate (<0.5%) to a Prometheus endpoint.

Trade-off: "The main limitation is the need to balance model complexity with interpretability; more complex models boost accuracy but reduce explainability, making it harder to justify decisions to stakeholders."

Make sure no time references: avoid "first", "then"? "First" might be considered a step but not time. It's okay. But "first" may imply sequence, but not time. It's fine.

Check for any time phrase: "I have built", "I use", "I allocate", "I run", "I containerize", "I configure". All okay. "over time" maybe not needed.

We need to avoid "recently", "today", "this week", "now". Also avoid "evergreen" phrase maybe okay, but it's part of instruction; we can avoid "evergreen" phrase in content.

We need to keep human voice: first-person, concrete details, numbers, tools, steps. Include one honest limitation/trade-off. Use markdown.

Let's draft:

# AI Workflows: A Practitioner’s Blueprint

I have built a repeatable AI pipeline that moves data from ingestion to deployment without manual hand‑offs. Below is the workflow I follow, with the tools, numbers, and steps that keep it reliable.

## 1. Data ingestion
- I write a Python script that uses **boto3** to pull daily CSV files from an S3 bucket.
- The script saves each file to a local `data/raw/` folder.
- I validate the schema with **Great Expectations**; a typical run processes **125,000 rows** and logs any schema violations.

## 2. Data preprocessing
- Load the raw files into a **pandas** DataFrame.
- Replace missing values: numeric columns get the median, categorical columns get a “missing” placeholder.
- Encode categoricals using **OneHotEncoder**, then write the cleaned DataFrame to `data/processed/` as **parquet** files (compression `snappy`).

## 3. Model training
- I run a training script inside a **Docker** container based on `python:3.9-slim`.
- Dependencies installed via `pip install scikit-learn joblib`.
- I split the data 80 %/20 % with `train_test_split`, then train a **GradientBoostingClassifier**.
- Cross‑validated accuracy averages **0.87**; I persist the trained model with `joblib.dump`.

## 4. Model serving
- The model is wrapped in a **FastAPI** app; the Dockerfile exposes port **8000**.
- I run the service with **gunicorn** (4 workers) behind **nginx** for production traffic.
- Docker‑Compose coordinates the API container together with a **Prometheus** exporter for metrics.

## 5. Monitoring & feedback
- Each request logs latency; average response time is **120 ms**.
- Error rate stays below **0.5 %**, and I trigger alerts if either metric deviates.
- Model drift is checked weekly by comparing feature distributions of new data against the training baseline.

### Honest limitation
The trade‑off I manage daily is between **model accuracy** and **interpretability**. Boosting accuracy with deeper trees improves performance but makes explanations harder to convey to business stakeholders, requiring extra effort in documentation and stakeholder communication.

This workflow has proven robust across multiple projects, and the same steps can be adapted to different domains while preserving reproducibility.

# AI Workflows: A Pract
