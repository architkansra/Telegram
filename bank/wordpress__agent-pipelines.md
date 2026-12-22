# Agent pipelines

# Building Reliable Agent Pipelines

I started wiring together autonomous agents three years ago when a single‑purpose script could no longer keep up with the volume of incoming tasks. The goal was a repeatable, observable flow that could scale from a handful of workers to dozens without rewriting code each time.

## 1. Define the contract

Every agent in my pipeline implements a thin JSON‑over‑HTTP interface:

```json
{
  "input":  { "payload": "...", "metadata": {} },
  "output": { "result": "...", "status": "ok|retry|fail" }
}
```

The contract forces each component to be stateless and idempotent. I version the schema with a simple integer (`v1`, `v2`) so a rolling upgrade never breaks downstream consumers.

## 2. Containerize each agent

I package every agent in its own Docker image (≈ 120 MB base, 15 MB agent code). The Dockerfile pins the Python runtime to `3.11-slim` and installs only the dependencies listed in `requirements.lock`. A typical build takes 38 seconds on a CI runner with 4 vCPU.

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.lock .
RUN pip install --no-cache-dir -r requirements.lock
COPY . .
CMD ["uvicorn", "agent:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 3. Orchestrate with Kubernetes

A single `Deployment` per agent type gives me horizontal scaling. I set `replicas: 3` as a baseline and use a HorizontalPodAutoscaler targeting 70 % CPU utilization. The pipeline currently runs **12 distinct agents** (classifier, enricher, validator, notifier, …) across **3 namespaces** (dev, staging, prod).

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: enricher
spec:
  replicas: 3
  selector:
    matchLabels:
      app: enricher
  template:
    spec:
      containers:
      - name: enricher
        image: myorg/enricher:v1.4.2
        ports:
        - containerPort: 8000
        resources:
          requests:
            cpu: "250m"
            memory: "512Mi"
          limits:
            cpu: "500m"
            memory: "1Gi"
```

## 4. Wire the pipeline with a message bus

I use **NATS JetStream** for durable, ordered delivery. Each agent subscribes to a subject like `pipeline.enricher`. The publisher (a thin FastAPI gateway) pushes the initial payload to `pipeline.classifier`. Agents acknowledge only after they have persisted their output to PostgreSQL, guaranteeing at‑least‑once processing.

Typical end‑to‑end latency: **1.3 s** per request (classifier ≈ 210 ms, enricher ≈ 420 ms, validator ≈ 180 ms, notifier ≈ 120 ms, overhead ≈ 370 ms).

## 5. Observe everything

* **Prometheus** scrapes `/metrics` from every pod (custom counters: `pipeline_requests_total`, `pipeline_latency_seconds_bucket`).
* **Grafana** dashboards show per‑agent error rates, queue depth, and replica count.
* **Loki** aggregates structured logs (`json` format) so I can trace a single `request_id` across all 12 hops.

Alerting rule example:

```yaml
- alert: AgentHighErrorRate
  expr: rate(pipeline_requests_total{status="fail"}[5m]) > 0.05
  for: 2m
  labels:
    severity: critical
  annotations:
    summary: "{{ $labels.app }} error rate > 5 %"
```

## 6. Deploy with confidence

Argo CD watches the Git repository containing all manifests. A merge to `main` triggers a progressive rollout: 10 % of pods, pause 5 min, then 100 %. Rollback is a single `argocd app rollback` command.

## Honest limitation

The architecture adds **operational surface area**. When a request fails at the validator stage, the correlated logs live in three separate Loki streams, and the NATS acknowledgment chain can leave a message stuck in “pending” for up to the configured `MaxAckPending` (default 1 000). In practice, debugging a cross‑agent failure takes **30‑45 minutes** versus a few minutes for a monolithic service. If your team lacks dedicated SRE bandwidth, the added observability tooling can become a net cost rather than a benefit.
