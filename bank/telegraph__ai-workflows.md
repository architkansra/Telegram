# AI workflows

## Building a Reliable AI Workflow

I design end‑to‑end AI pipelines that stay functional months after creation. My typical setup runs on a Linux VM with 16 GB RAM, an 8‑core CPU, and a Docker container that houses the entire stack.

**1. Data ingestion**  
I pull raw text files from a public S3 bucket using the `boto3` library. Each file is stored in a SQLite database after a quick validation step that checks for empty lines and enforces a maximum line length of 5 KB. The validation script runs in under 2 seconds per file.

**2. Pre‑processing**  
Using pandas, I tokenize the text into 512‑token chunks, discarding any chunk that exceeds the model’s context window. I keep a running count of processed tokens; a typical day sees about 4 500 000 tokens passed through this stage.

**3. Prompt engineering**  
I build prompt templates with LangChain, inserting the pre‑processed chunks into a structured format:

```python
prompt = PromptTemplate(
    input_variables=["context"],
    template="Summarize the following passage in two sentences:\n\n{context}"
)
```

The template is version‑controlled in a Git repository, allowing rollback without manual edits.

**4. API call**  
I send each chunk to the OpenAI API with a temperature of 0.7 and a maximum token limit of 1500. The average cost per request is $0.015 for 1 000 tokens, and the mean latency is 250 ms. I batch up to 10 requests per API call to reduce overhead, which improves throughput to roughly 5 000 tokens per second on the VM.

**5. Post‑processing**  
After receiving the API response, I run a lightweight regex check to ensure the output contains at least two sentences. If the check fails, the request is retried once before the result is discarded.

**6. Storage and monitoring**  
Results are written to a SQLite table with columns for `request_id`, `input_tokens`, `output_tokens`, `response_time`, and `status`. I expose a FastAPI endpoint that queries this table, and Prometheus scrapes metrics every 30 seconds. Alerts trigger if the error rate exceeds 2 % or if average latency surpasses 500 ms.

**7. Deployment**  
The Docker image is built with a multi‑stage build that copies only the necessary dependencies, keeping the final image under 350 MB. I use GitHub Actions for CI, running unit tests and a smoke test that sends a dummy request to the API before pushing the image to a private registry.

### Honest limitation / trade‑off
The main trade‑off is cost versus accuracy: expanding the context window from 1 000 to 2 000 tokens improves factual precision on complex prompts, but it raises API cost by roughly 30 % and adds 100 ms to average latency. I mitigate this by capping context size at 2 000 tokens and by batching requests, accepting a modest loss in nuance for budget predictability.
