# AI agent workflows

# Building Reliable AI Agent Workflows

I design AI agent workflows for a small automation startup that handles data extraction, report generation, and customer support triage. The system runs on a single Linux server with 8 CPU cores, 32 GB RAM, and a modest GPU for occasional inference. Below is the step‑by‑step workflow I use, with concrete tools, numbers, and a realistic limitation.

## Define the concrete objective  

My first step is to write a single, measurable goal. For example, “extract the order date, total amount, and product SKU from each PDF invoice and store the results in a CSV file.” I quantify success as achieving at least 95 % extraction accuracy on a test set of 500 invoices.

## Choose the LLM and API  

I use the OpenAI GPT‑4 model via the official API. The cost is $0.0005 per 1 000 tokens, which keeps the monthly expense under $30 for the current workload. I set a maximum token limit of 2000 per request to control cost and avoid truncation.

## Design the prompt template  

I craft a prompt that includes:  

1. A clear instruction (“You are an invoice parser.”)  
2. The input format description (PDF file).  
3. The exact output schema (JSON with fields `order_date`, `total_amount`, `product_sku`).  

During testing, I vary the temperature setting from 0.0 to 0.3. A temperature of 0.1 yields the best balance of determinism and flexibility, giving an average precision of 96 % on the validation set.

## Integrate tooling  

To handle PDFs, I call the `pdfplumber` Python library, which extracts text in under 50 ms per page on the server CPU. For calculations, I expose a simple calculator tool that returns the result of arithmetic expressions; the agent invokes it when the invoice contains a subtotal that must be summed with tax. I also add a file‑system watcher that triggers the agent when a new PDF appears in the `incoming/` directory.

## Add validation and error handling  

After the LLM returns JSON, I run a validator that checks:  

* All required fields are present.  
* The date matches the ISO‑8601 pattern (`YYYY‑MM‑DD`).  
* The total amount is a positive number with two decimal places.  

If validation fails, the agent retries up to three times with a different random seed. In my logs, the retry rate is 2 % and the average latency increase per retry is 120 ms.

## Deploy and scale  

I containerize the workflow with Docker, using the `python:3.11-slim` image. The container runs as a systemd service that restarts automatically on failure. With the current hardware, I can process 1200 invoices per hour, which translates to roughly 10 000 per day. Scaling horizontally is straightforward: I duplicate the service behind a load balancer, and each instance consumes about 4 GB RAM.

## Honest limitation  

The main trade‑off is latency versus accuracy. Adding an extra verification step — such as a second LLM call to re‑read ambiguous fields — boosts accuracy by about 2 % but adds 250 ms of processing time per invoice. In scenarios where near‑real‑time response is critical, I prioritize speed and accept a modest 1 % drop in accuracy.

## Conclusion  

By following these concrete steps — clear objective definition, precise model selection, well‑structured prompts, reliable tool integration, rigorous validation, and measured deployment — I have
