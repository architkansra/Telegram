# AI agent workflows

# AI Agent Workflows

When I need to automate a mental task that would otherwise require manual iteration, I construct an AI agent workflow that links prompts, tools, and external knowledge bases. The resulting system runs continuously, handles thousands of requests, and can be reproduced with a few concrete steps.

## 1. Define the Agent’s Objective  
I start by writing a one‑sentence statement of the agent’s purpose. For example: “Extract product specifications from supplier PDFs and store them in a structured database.” This clear objective guides every subsequent design decision.

## 2. Choose an Orchestration Framework  
I use **LangChain** because it provides ready‑made components for prompt management, tool calling, and memory. The framework’s modular design lets me swap out components without rewriting the core logic.

## 3. Set Up the Execution Environment  
- **Language**: Python 3.11  
- **Container**: Docker image `python:3.11-slim`  
- **Resources**: 4 vCPU cores, 16 GB RAM, 50 GB SSD storage  

The container isolates dependencies and ensures reproducibility across machines.

## 4. Implement the Prompt Template  
I craft a prompt that includes:  
- A concise instruction (e.g., “Read the PDF and list each product’s name, SKU, and price”).  
- An example input/output pair to anchor the model’s behavior.  
- A token limit of 1500 tokens to control cost.  

The final prompt string is stored in a JSON file and loaded at runtime.

## 5. Connect to External Knowledge  
For factual look‑ups, I integrate **Pinecone** as a vector store. I pre‑index supplier product descriptions, then query Pinecone with the extracted text to retrieve relevant snippets. This reduces hallucination and keeps the agent grounded.

## 6. Add Tool Capabilities  
I expose two custom tools via the LangChain `Tool` class:  
1. **PDFReader** – a wrapper around `PyPDF2` that extracts text from uploaded files.  
2. **DatabaseWriter** – a function that inserts JSON records into a PostgreSQL table using `psycopg2`.  

Both tools are invoked only after the agent confirms the needed data via the prompt.

## 7. Orchestrate with a Workflow Engine  
I employ **n8n** to schedule the agent’s execution. A simple workflow consists of:  
- An HTTP trigger that receives a PDF URL.  
- A “Run Agent” node that calls the LangChain script.  
- A “Store Result” node that writes the output to PostgreSQL.  

The n8n instance runs on a separate 2 vCPU, 8 GB RAM VM, keeping the agent’s heavy lifting isolated.

## 8. Monitor and Log  
Logging is handled by **ELK Stack** (Elasticsearch, Logstash, Kibana). Each agent invocation writes a JSON line containing:  
- Request ID  
- Input token count  
- Output token count  
- Latency in milliseconds (average 350 ms)  
- Cost in USD (≈ $0.50 per 1 000 tokens)  

These metrics allow me to spot bottlenecks and optimize token usage.

## 9. One Honest Limitation  
The primary trade‑off is **cost versus latency**. Larger language models (e.g., 30 B parameters) improve reasoning quality but increase token consumption and response time, driving up operational expenses. I mitigate this by selecting a 13 B model for most tasks, reserving the larger model only for complex reasoning steps where the extra quality just
