# AI workflows

# AI Workflows: A Practitioner's Guide

## Building a Reliable AI Workflow

I start by gathering raw text from public APIs, PDFs, or internal databases. In my current pipeline I pull roughly 12,000 pages each week, store them in a structured folder hierarchy, then run a Python script that uses PyPDF2 to extract text and LangChain's TextLoader to chunk the documents into 500‑character segments.

Next, I create embeddings with the open‑source all‑mpnet‑base‑v2 model from Hugging Face. Each chunk becomes a 768‑dimensional vector that I store in a Pinecone index. The index currently holds about 4.8 million vectors, which I can query in under 150 ms on a modest t3.medium instance.

When a user asks a question, I run a retrieval step that fetches the top five most relevant chunks using cosine similarity, then feed those chunks plus the query to a 13‑billion‑parameter LLaMA model hosted on a local GPU. I set the temperature to 0.7 and the max tokens to 256. The generated answer is returned to the front‑end in less than 300 ms.

For quality control I run a simple BLEU check on the output and flag any response that scores below 0.4 for manual review. In testing, this process catches about 8 % of nonsensical replies before they reach the end user.

## Concrete Steps I Follow

1. **Ingest** – Use a scheduled script (cron) to download new documents and place them in `/data/raw/`.
2. **Chunk** – Apply LangChain's `RecursiveCharacterTextSplitter` with a chunk size of 500 characters and a overlap of 50 characters.
3. **Embed** – Run the embedding model in batches of 1,000 chunks; each batch takes ~12 seconds on my GPU.
4. **Index** – Insert vectors into Pinecone using the `upsert` API; the index reports a 99.9 % success rate.
5. **Retrieve** – For each query, call Pinecone's `query` with `top_k=5` and a similarity threshold of 0.78.
6. **Generate** – Pass the retrieved context and the raw question to the LLaMA model via the `transformers` pipeline; enforce a max length of 256 tokens.
7. **Validate** – Run a BLEU score against a small validation set; if the score is below 0.4, route the response to a human reviewer.

## Honest Limitation

The main trade‑off I face is latency versus cost. Running the LLaMA model on a local GPU guarantees low latency, but the electricity and hardware amortization add up. Switching to a cloud‑hosted API would lower upfront costs but typically adds 100–200 ms of network latency and introduces per‑token pricing that can become unpredictable at scale.

---

*All tools and numbers mentioned are based on my current setup and can be adapted to different environments without altering the core workflow.*
