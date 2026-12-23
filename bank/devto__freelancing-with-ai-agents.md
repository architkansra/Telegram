# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, turning raw language models into repeatable services that clients can rely on. Below is the workflow I follow, the tools I use, the pricing structure that works for me, and the honest trade‑off I manage every day.

## Defining the Service

1. **Identify a niche** – I focus on generating concise, data‑driven summaries for business reports. This narrow scope lets me reuse prompts and context pipelines across multiple clients.  
2. **Package the offering** – I sell a monthly retainer that includes a set number of reports (e.g., 10 per month) plus a per‑report surcharge for extra work. My standard package is $1,200 per month for up to 10 reports, with a $120 fee for each additional report.  
3. **Set clear deliverables** – I specify the format (Markdown with embedded tables), the maximum word count per report (800 words), and the turnaround time (48 hours after receiving the source data).  

## Building the Agent

1. **Framework** – I use LangChain to orchestrate the workflow, combining a prompt template, a retrieval component, and a verification step.  
2. **Context store** – Pinecone holds the vector embeddings of the client’s source documents, allowing the agent to retrieve relevant passages in under 200 ms.  
3. **Model** – I query OpenAI’s GPT‑4 API (128k context window) for generation; the cost is $0.03 per 1,000 tokens, which translates to roughly $2 per report at my current usage.  
4. **Automation** – A GitHub Actions pipeline runs nightly to test the agent on a sample dataset, flagging any hallucinations before a client request is processed.  

## Client Acquisition

1. **Outreach** – I post a short case study on a professional forum, highlighting a 30 % reduction in report‑writing time for a previous client. The case study includes concrete metrics: 5 reports per week, 2 hours saved per report, and a 95 % client satisfaction score.  
2. **Proposal** – I send a one‑page proposal that lists the scope, timeline, and pricing. I include a short demo video (2 minutes) that shows the agent producing a sample summary from a public dataset.  
3. **Contract** – I use a simple freelance agreement that outlines payment terms (50 % upfront, 50 % on delivery) and a clause for scope changes.  

## Daily Workflow

- **Morning (2 hours)** – Pull new source documents from the client’s shared drive, update the Pinecone index, and run the automated test suite.  
- **Midday (3 hours)** – Generate reports, run the verification script that checks for factual consistency (using a secondary LLM), and format the output.  
- **Afternoon (1 hour)** – Review the final deliverable, respond to client queries, and invoice through Stripe.  

## Tools and Numbers

- **LangChain** (v0.2.1) – orchestration framework  
- **Pinecone** – vector store (cost $0.15 per 1,000 stored vectors)  
- **OpenAI GPT‑4** – $0.03 per 1,000 tokens  
- **GitHub Actions** – free tier for CI testing  
- **Stripe** – 2.9 % + $0.30 per transaction  

My monthly tool cost
