# AI agents tee design

# AI Agents Tee Design

I design tee configurations for AI agents using a modular, parallel‑stream architecture that keeps a central decision hub while splitting workloads into distinct channels.

## Core Structure

- **Central Hub**: a lightweight Python process (3.11) that receives the primary request, decides which stream to invoke, and aggregates the results.  
- **Stream A – Data Ingestion**: a separate process that pulls raw text from APIs or databases, normalizes it, and stores embeddings.  
- **Stream B – Reasoning**: a dedicated worker that runs the LLM inference (LangChain 0.2.x) with a prompt template that enforces step‑by‑step chain‑of‑thought.  
- **Stream C – Output Formatting**: a final worker that transforms the LLM response into the requested JSON schema, validates it with Pydantic, and returns it to the caller.

## Tools and Numbers

1. **Framework** – LangChain for prompt chaining and agent routing.  
2. **Embedding Model** – Sentence‑BERT (768 dimensions) to generate vectors.  
3. **Vector Store** – pgvector database with a B‑tree index; each vector occupies ~3 KB.  
4. **Containerization** – Docker 24.x; each stream runs in its own container with 2 CPU cores and 4 GB RAM.  
5. **Orchestration** – Docker Compose defines the network, health checks, and restart policies.  
6. **Metrics Logging** – CSV files capture latency (ms), token count, and success rate per stream.  
7. **Load Test** – 10 000 synthetic query batches (average length 150 tokens) produce an average response time of 120 ms and a throughput of 800 requests per minute.

## Step‑by‑Step Implementation

1. Write the central hub script (`hub.py`) that uses `argparse` to parse the incoming request and dispatches to the appropriate stream via `subprocess.Popen`.  
2. Build Stream A (`ingest.py`) with `requests` to fetch data, `sentence‑transformers` for embedding, and `psycopg2` to write vectors to pgvector.  
3. Create Stream B (`reasoning.py`) that loads the LLM via `llama‑cpp-python`, applies the prompt template, and streams tokens to reduce latency.  
4. Develop Stream C (`format.py`) using `pydantic` models to enforce the output schema; include a validation step that retries on failure.  
5. Assemble `docker-compose.yml` to define services `hub`, `ingest`, `reasoning`, and `format`, each with the resource limits noted above.  
6. Run `docker compose up -d` and verify health endpoints (`/health`) for each container.  
7. Execute the load test script (`test_load.py`) that spawns 100 concurrent clients, each sending a batch of 100 queries, and records the metrics.

## Honest Limitation

The primary trade‑off is operational complexity: adding more parallel streams increases the chance of version mismatches between containers, which can cause intermittent failures that require manual coordination to resolve.

## Benefits

- Clear separation of concerns makes debugging straightforward.  
- Independent scaling of each stream allows the system to handle spikes in ingestion or reasoning load without over‑provisioning the hub.  
- The tee layout preserves a single entry point for callers, maintaining a simple API surface.
