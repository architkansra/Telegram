# AI agent workflows

# AI Agent Workflows

I have built a reliable AI agent workflow that runs continuously, handling tasks from data scraping to report generation. The system is designed to be self‑contained, modular, and easy to reproduce on any machine with modest resources.

## Core Components

- **Python 3.11** as the runtime environment.  
- **LangChain** for chaining together prompts, memory, and tools.  
- **Chroma** vector database for storing context snippets.  
- **OpenAI API** (or any compatible LLM endpoint) for reasoning.  
- **Llama 2 7B** running locally for low‑latency inference when internet access is limited.  
- **16 GB RAM** and a **1 TB SSD** to keep loading times under 250 ms per step.

## Step‑by‑Step Implementation

1. **Ingest data**  
   I scrape a list of URLs, download the HTML, extract the main text with BeautifulSoup, and store each chunk (≈200 words) in a Chroma collection. This step usually takes 2–3 minutes for a batch of 200 pages.

2. **Load context**  
   When a user request arrives, I query Chroma for the top‑5 most relevant chunks using a similarity score threshold of 0.78. The retrieved context is concatenated into a single prompt.

3. **Define the reasoning prompt**  
   I use a structured template that includes:  
   - A clear role (“You are a concise analyst”)  
   - The user question  
   - The retrieved context (max 1500 tokens)  
   - An instruction to output a JSON object with keys `summary`, `action_items`, and `confidence`.  

   The prompt template is stored as a JSON file and loaded at startup.

4. **Invoke the LLM**  
   I send the assembled prompt to the LLM with a temperature of 0.2 and a timeout of 2 seconds. For local Llama 2 7B, I run the inference on a single GPU core, achieving an average latency of 600 ms.

5. **Post‑process output**  
   The raw LLM response is parsed with a regex that extracts the JSON fields. If parsing fails, I fall back to a simple heuristic that trims the first line and re‑tries. This step takes <50 ms.

6. **Return the result**  
   The final JSON is sent back to the caller, and a short human‑readable summary is displayed in the UI.

## Limitations and Trade‑offs

The primary trade‑off is the need for careful prompt engineering. Crafting a prompt that reliably yields the desired JSON format can require several hours of iteration, and any change in the LLM model may break the parser. To mitigate this, I version the prompt files and include automated tests that verify the JSON schema after each model upgrade.

Overall, the workflow delivers consistent results, runs on modest hardware, and can be adapted to many domains without rewriting core logic. The system’s durability makes it a solid emergency backup for any online‑earning operation.
