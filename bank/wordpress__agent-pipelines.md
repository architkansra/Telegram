# Agent pipelines

# Building Agent Pipelines That Actually Work in Production

I've spent the last eighteen months wiring up agent pipelines for a document-processing system that handles about 40,000 PDFs a month. The architecture has changed three times. Here's what stuck.

## The Shape of the Problem

Most tutorials show you a single agent doing one thing: "summarize this text" or "extract these fields." Real workloads don't look like that. They look like: ingest → classify → route → extract → validate → enrich → store → notify. Each step has different latency requirements, different failure modes, and different retry logic.

My first attempt was a single LangChain chain with six tools. It worked fine for demos. In production it failed three ways: context window overflow on large documents, no visibility into which step broke, and retries re-running expensive upstream steps unnecessarily.

## The Pipeline Architecture That Survived

### Stage 1: Ingest and Normalize

Every document hits a FastAPI endpoint that writes to S3 and publishes a message to RabbitMQ. The message contains only the S3 key and a correlation ID. Nothing else. This keeps the queue lightweight and lets me replay any document by re-publishing its message.

```python
# producer side
async def ingest(file: UploadFile, correlation_id: str):
    key = f"raw/{correlation_id}/{file.filename}"
    await s3.put_object(Bucket=BUCKET, Key=key, Body=await file.read())
    await rabbit.publish("ingest", {"key": key, "correlation_id": correlation_id})
```

### Stage 2: Classification Router

A lightweight classifier (DistilBERT, 66MB, runs in 120ms on CPU) reads the first 2,000 characters from S3 and emits a document type: `invoice`, `contract`, `medical_record`, `other`. This determines the downstream extraction pipeline.

The classifier lives in its own container with a `/predict` endpoint. The pipeline worker calls it via HTTP with a 5-second timeout and 3 retries. If classification fails, the message goes to a dead-letter queue with the error logged. I don't retry classification failures automatically—they usually mean a corrupted PDF or a new document type we haven't trained for.

### Stage 3: Type-Specific Extraction

Each document type has its own extraction agent. They share a common interface:

```python
class ExtractionAgent:
    async def extract(self, s3_key: str) -> ExtractionResult:
        ...
```

**Invoice agent**: Uses LayoutLMv3 fine-tuned on 3,400 annotated invoices. Runs on a single T4 GPU. Average latency 2.3 seconds per page. Extracts 47 fields including line items.

**Contract agent**: Two-step. First, a clause segmenter (LegalBERT, CPU, 800ms) splits the document into sections. Second, a field extractor (Flair NER + regex post-processing) pulls parties, dates, governing law, termination clauses. Total ~3.1 seconds for a 15-page contract.

**Medical record agent**: This one's messy. OCR via Tesseract 5.3 (configured with `--psm 6 --oem 1` for dense tables), then a custom rule engine for lab values, medication tables, and diagnosis codes. No ML model performed better than the rule engine on our test set of 1,200 records. Latency: 8-12 seconds per record because of OCR.

Each agent writes structured JSON to S3 at `extracted/{correlation_id}/{doc_type}.json` and publishes a completion message.

### Stage 4: Validation and Enrichment

A validation worker picks up extraction results. It runs:
- Schema validation (Pydantic models, strict mode)
- Business rule checks (invoice totals match line items, contract dates are chronological)
- External lookups (vendor master data via internal API, ICD-10 code validation)

Failed validations go to a review queue with specific error messages. Passed results get enriched—vendor names normalized, currency converted to USD using a daily rate table, medical codes mapped to internal taxonomies—and written to `validated/{correlation_id}.json`.

### Stage 5: Persistence and Notification

Final writer upserts into PostgreSQL (one table per document type, partitioned by month). Then publishes to a notification topic that downstream systems consume: accounting gets invoices, legal gets contracts, clinical gets medical records.

## Observability That Saved Me

Every stage emits structured logs with the correlation ID. I use Loki for log aggregation and Grafana for dashboards. Key metrics:
- **End-to-end latency** (p50: 4.2s, p95: 18s, p99: 45s)
- **Stage-level latency** so I know if OCR or the LLM call is the bottleneck
- **Retry rate per stage** (target < 2%)
- **Dead-letter queue depth** (alert if > 50)

I also sample 1% of successful extractions for human review weekly. Catches drift that metrics miss.

## The Honest Trade-off

This architecture costs about $2,300/month in GPU time (T4 × 2 for invoice extraction, CPU for everything else) plus $400 for managed RabbitMQ and S3. A monolithic LLM call with a 128k context window would cost roughly $1,100/month at current API prices for the same volume—but it would fail on 40-page contracts, give me no stage-level visibility, and retry the whole thing on any error.

The pipeline approach is more operational overhead: six services to deploy, monitor, and version. But when the medical record OCR starts hallucinating drug dosages because a new scanner produces different noise patterns, I can fix just that agent without touching invoice extraction.

## What I'd Change Next

The contract agent's two-step design adds latency. I'm experimenting with a single Longformer model (4,096 tokens) that does segmentation and extraction in one forward pass. Early tests show 1.8s total vs 3.1s, but F1 on termination clauses dropped from 0.91 to 0.84. Not worth it yet.

Also: the validation worker does external API calls synchronously. Should move those to async with a callback pattern, but that adds complexity to the retry logic. Still weighing it.

---

**Tools mentioned**: FastAPI, RabbitMQ, S3, LangChain (abandoned), DistilBERT, LayoutLMv3, LegalBERT, Flair, Tesseract 5.3, Pydantic, Loki, Grafana, PostgreSQL, Longformer.
