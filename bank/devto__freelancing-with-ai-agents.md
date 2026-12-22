# Freelancing with AI agents

# Freelancing with AI Agents

I run a freelance practice that delivers AI‑generated content and data pipelines for marketing and analytics teams. Below is the exact workflow I use, the tools I rely on, the numbers that keep the business viable, and the single limitation I accept as part of the trade‑off.

## Define the service and scope  

I specialize in extracting key insights from raw PDFs and turning them into concise briefing documents. Each deliverable is a 2‑page PDF with three bullet‑point summaries and a short executive summary. I set a fixed scope of 5 PDFs per project to keep the effort predictable.

## Choose the AI model and API  

I use the GPT‑4 model via the official OpenAI API. The API key is stored in a GitHub secret, and I limit each request to 2,000 tokens, which costs roughly $0.03 per request. My average project consumes 12 requests, resulting in an API expense of about $0.36 per job.

## Build the intake and automation pipeline  

1. **Client intake** – I embed a Google Form on my website. The form captures the PDF URLs, required format, and deadline.  
2. **Trigger** – The form response fires a Make scenario (formerly Integromat).  
3. **API call** – Make sends each PDF URL to the OpenAI endpoint, receives the generated text, and stores the result in a Notion database.  
4. **Notification** – A Slack webhook posts a short status message to the client’s channel, and a Stripe invoice is generated automatically via the Stripe API.

## Set pricing and calculate margins  

I charge a flat fee of $150 per project. After deducting the $0.36 API cost and allocating 2 hours of my time (valued at $50 per hour), the net profit per project is $48. This structure lets me scale without hourly billing headaches.

## Manage revisions and quality control  

Each project includes up to two revision rounds. I allocate 2 hours per project for manual review, checking for formatting inconsistencies and factual accuracy. This extra time is the honest limitation: AI‑generated text can contain subtle hallucinations that require human correction, which adds to the workload.

## Tools and numbers at a glance  

- **Google Forms** – client data capture  
- **Make** – workflow automation (scenario count: 12 active scenarios)  
- **OpenAI GPT‑4 API** – $0.36 average cost per project  
- **Notion** – project tracking database (45 active entries)  
- **Stripe** – invoicing (average of 12 invoices per month)  
- **GitHub** – code snippets and secret management  

## Honest trade‑off  

The main trade‑off is the need for manual quality checks. While the AI handles the bulk of the content generation, I must spend time verifying that the output meets my formatting standards and remains factually sound. This extra effort reduces pure automation but preserves client satisfaction and reduces the risk of costly revisions later.

## Why this works long‑term  

The workflow is fully repeatable, so I can onboard new clients without rebuilding processes. The fixed scope, clear pricing, and automated invoicing keep cash flow predictable, and the API cost per project stays low enough to maintain healthy margins. As long as the core service — turning raw PDFs into concise briefings — remains in demand, this model can be sustained indefinitely.
