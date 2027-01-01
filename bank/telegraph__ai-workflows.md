# AI workflows

# Building AI Workflows That Actually Ship

I've spent the last two years stitching together language models, vector databases, and orchestration layers into systems that run in production. Most tutorials show you a clever prompt chain. Few show you what breaks at 3 AM when the API latency spikes.

Here's what I've learned building workflows that process 50,000 documents a month.

## The Architecture That Held Up

**Ingestion layer**: I use a simple Python script with `unstructured` library to parse PDFs, Word docs, and HTML into clean markdown. Chunk size 800 tokens, overlap 150. This handles 90% of document types without custom parsers.

**Embedding pipeline**: `text-embedding-3-small` at $0.02 per 1M tokens. I batch 100 chunks per API call, retry with exponential backoff (max 3 retries). Costs about $12/month for our volume.

**Vector store**: Pinecone serverless. 1536 dimensions, cosine similarity. I namespace by client and document type—makes deletion trivial when contracts expire.

**Retrieval**: Hybrid search. Dense vectors for semantic match, BM25 for exact keyword hits. Weight 0.7 dense / 0.3 sparse. Returns top 8 chunks, then rerank with `cross-encoder/ms-marco-MiniLM-L-6-v2` locally on a T4 GPU. Adds 120ms latency but cuts hallucination by roughly 40% in my eval set.

**Generation**: GPT-4o-mini for most tasks, GPT-4o only when the prompt exceeds 16k tokens or needs complex reasoning. Temperature 0.1, top_p 0.9. System prompt includes 3 few-shot examples pulled from our annotated eval set.

**Observability**: LangSmith for tracing, custom dashboard for cost/latency/quality per workflow. Alert if p95 latency > 3s or error rate > 2%.

## The Prompt Pattern That Scales

```
You are a [role]. Your task is [specific outcome].

Context:
{retrieved_chunks}

Constraints:
- Cite sources inline like [doc_3]
- If uncertain, say "I don't have enough information"
- Output JSON matching this schema: {schema}

Examples:
{3_few_shot_examples}

Input: {user_query}
```

Every workflow uses this template. Only the role, schema, and examples change. Version control the prompts in Git—treat them like code.

## Evaluation: The Part Everyone Skips

I built a 200-question eval set from real user queries, annotated with expected answers and source documents. Run it nightly via GitHub Actions.

Metrics I track:
- **Faithfulness**: Does the answer contradict retrieved context? (target > 95%)
- **Answer relevance**: Does it actually address the question? (target > 90%)
- **Citation accuracy**: Are cited chunks actually relevant? (target > 93%)

When faithfulness drops below 92%, I know the retriever is pulling garbage or the prompt needs tightening.

## One Honest Trade-off

**Local reranking saves money but caps throughput.** The cross-encoder on a single T4 handles ~15 queries/second. At peak we hit 40 QPS and latency balloons. Options: batch rerank requests (adds complexity), provision more GPUs (costs $0.35/hr each), or accept higher hallucination risk by skipping rerank for low-stakes queries. I chose the last one—flagged in the UI as "fast mode"—and users barely noticed.

## The Stack in One File

```
requirements.txt
unstructured==0.14.6
openai==1.35.0
pinecone==3.1.0
sentence-transformers==3.0.0
langsmith==0.1.90
```

Total monthly infra: ~$180 (Pinecone $60, OpenAI $50, GPU $70). Engineering time: 2 weeks to v1, 6 months of incremental hardening.

## What I'd Do Differently

Start with evals before writing a single line of pipeline code. The first 50 annotated examples would have caught the chunking strategy that butchered table-heavy financial docs. I discovered that at month 4.

---

*Running this in production since early 2024. The architecture hasn't changed—only the prompts, the eval set, and the confidence thresholds.*
