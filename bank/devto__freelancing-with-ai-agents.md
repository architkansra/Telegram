# Freelancing with AI agents

# Freelancing with AI Agents

## Overview
I offer freelance services that leverage AI agents to automate repetitive client work, extract insights from unstructured data, and generate content at scale. By treating the agent as a programmable teammate, I can deliver consistent results without the variability of human fatigue.

## My Toolset
- **LangChain** (Python library) – I use version 0.13 to orchestrate prompts, memory, and tool calls.  
- **OpenAI GPT‑4** – API cost is $0.03 per 1,000 tokens; I typically stay under 100,000 tokens per month, keeping expenses around $3.  
- **Pinecone** – A vector database for storing embeddings; my subscription is $15 per month for 1 GB of storage and 100,000 vector searches.  
- **Zapier** – I connect the agent to external services (e.g., Gmail, Google Sheets) with “Zap” triggers that fire when a new request lands in a designated folder.  
- **Notion** – I log project milestones and client communications; the free tier supports unlimited pages, which I use for a single workspace.  

## Step‑by‑Step Workflow
1. **Define the client request** – I receive a brief in a shared Notion page, for example “Summarize 20 blog posts and produce a 500‑word executive summary.”  
2. **Select the model** – I choose GPT‑4 for its reasoning capability; I set the temperature to 0.2 to ensure deterministic output.  
3. **Create the agent skeleton** – In a Python file, I import `langchain.llms.OpenAI`, load the API key from an environment variable, and instantiate a `PromptTemplate` that encodes the task description.  
4. **Add data access** – I write a function that queries Pinecone, retrieves relevant embeddings for the blog posts, and feeds them to the agent via a `RetrievalQA` chain.  
5. **Test and iterate** – I run the script locally with a sample set of posts; I adjust the prompt wording and the number of retrieved documents until the summary meets the 500‑word target.  
6. **Deploy via Zapier** – I set a Zap that watches the Notion “Incoming Requests” table; when a new row appears, the Zap triggers a webhook that runs the script on a cheap AWS Lambda instance (cost ≈ $0.20 per execution).  
7. **Deliver the output** – The Lambda writes the final summary back to the Notion page and optionally emails the client using Gmail; the Zap logs success or failure in a Google Sheet.  

## Pricing Model
- **Hourly rate:** $55 per hour for the design, testing, and maintenance of custom agents.  
- **Project fee:** For a typical 5‑hour engagement (setup, testing, deployment), I charge $275, which includes one round of revisions.  
- **Token‑based add‑on:** If a client requests additional data processing beyond the baseline 100,000 tokens, I bill $0.02 per extra 1,000 tokens.  

## Honest Limitation / Trade‑off
The primary trade‑off is the upfront development time required to build a reliable agent. Crafting the prompt, integrating the vector store, and debugging the Lambda execution can consume several hours before the tool becomes repeatable. While this initial investment reduces long‑term labor costs, it means that new clients may experience a delay of 1–2 days before the first deliverable
