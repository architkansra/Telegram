# AI workflows

# Building AI Workflows That Actually Work: A Practitioner's Guide

I've spent countless hours staring at blank code files and wondering where my AI project went wrong. The difference between a prototype that works once and a workflow that scales reliably comes down to structure, not magic.

## The Foundation: Data Pipeline First

Before touching a single model, I map out my data journey. I start with a simple CSV structure: inputs in column one, expected outputs in column two, and metadata in column three. This isn't sexy, but it's saved me from rebuilding datasets three times already.

My current preference is SQLite for storage—yes, a single file database—because it handles concurrent writes without the overhead of PostgreSQL setup. For preprocessing, I chain operations using `pandas` pipes:

```python
def clean_text(df):
    df['cleaned'] = df['raw'].str.lower().str.replace(r'[^a-z\s]', '', regex=True)
    return df

pipeline = (df
    .pipe(clean_text)
    .assign(word_count=lambda x: x['cleaned'].str.split().str.len())
)
```

## Model Selection: Less Is More

I stopped chasing the latest model release months ago. Instead, I test three baselines: a small distilled model (200M parameters), a medium general model (7B), and my fallback—simple heuristics or rule-based patterns.

For text classification, I default to `distilbert-base-uncased` because it balances speed and accuracy. I load it with `transformers`:

```python
from transformers import pipeline

classifier = pipeline(
    "text-classification",
    model="distilbert-base-uncased-finetuned-sst-2-english",
    device=0  # GPU
)
```

The trade-off? I lose some performance on niche domains, but I gain consistency across projects.

## Automation Layer: Keep It Dumb, Keep It Working

I use `prefect` for orchestration, but I've also run successful workflows with plain bash scripts. The key is state tracking:

```yaml
# prefect flow
- task: validate_input_data
  retry: 2
- task: preprocess_batch
  depends_on: validate_input_data
- task: run_inference
  timeout: 300
- task: postprocess_results
```

I check data validity before processing—missing files crash entire pipelines when I let them. A simple file existence check prevents most failures.

## Evaluation That Matters

I generate predictions in batches of 500 and write results to Parquet files for analysis. I calculate three metrics always: precision at top-1, precision at top-5, and processing time per item.

```python
from sklearn.metrics import precision_score

# Always compare against ground truth
precision = precision_score(y_true, y_pred, average='weighted')
```

I log everything to Weights & Biases, but I've also used plain JSON files when I need offline access.

## Deployment: Containerize or Die

I build Docker images with multi-stage builds to keep sizes under 1GB:

```dockerfile
FROM python:3.10-slim as builder
COPY requirements.txt .
RUN pip install --user -r requirements.txt

FROM python:3.10-slim
COPY --from=builder /root/.local /root/.local
COPY src/ /app/
CMD ["python", "/app/main.py"]
```

My current limitation: I don't handle model updates automatically. Every new version requires manual redeployment, which adds 2-3 hours of work per update but prevents unexpected behavior changes.

## Monitoring: Trust Nothing

I set up health checks that verify three things: input data format, model response time, and output structure. Alerts go to Slack with a specific channel for each model.

```python
def health_check():
    start = time.time()
    result = classifier("test input")
    latency = time.time() - start
    
    if not isinstance(result, list) or len(result) == 0:
        raise ValueError("Invalid output structure")
    
    if latency > 2.0:
        raise TimeoutError("Model too slow")
```

## The Reality Check

My workflows aren't perfect. I still lose data occasionally during edge cases where text encoding breaks. I handle this with try-except blocks around individual records, logging failures to a separate file for manual review. It's not elegant, but it keeps production running.

The goal isn't building the fanciest pipeline—it's building one you can actually maintain when things go wrong at 11 PM.
