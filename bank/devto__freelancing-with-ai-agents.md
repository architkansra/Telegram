# Freelancing with AI agents

# Freelancing with AI Agents

I started my freelance AI agent business by identifying a repetitive data‑cleanup task for a small marketing agency. The client needed a script that could read CSV files, remove duplicate rows, and generate summary statistics without manual intervention.

**Choosing the toolchain**  
I built my environment with Python 3.11 inside a virtualenv, then installed `langchain` (v0.2.12) and the OpenAI API (GPT‑4). I set the token budget at $0.02 per 1,000 tokens, which keeps the cost predictable for short‑lived jobs.

**Defining the agent’s role**  
I wrote a concise prompt that instructs the agent to:
1. Load a CSV from a provided URL.  
2. Detect and drop duplicate rows based on a composite key.  
3. Compute basic metrics (row count, unique values, missing percentages).  
4. Output a JSON report and a cleaned CSV file.

The prompt is limited to 300 tokens to stay within the cost ceiling and to force the model to stay focused.

**Implementation steps**  
- **Step 1 – Set up the agent**  
  I created a `AgentExecutor` with the `ZeroShotReactDescription` chain, feeding it the prompt above and the OpenAI LLM.  
- **Step 2 – Add tooling**  
  I attached a custom Python tool that runs `pandas` commands; the agent learns to call this tool via the `tool_call` directive.  
- **Step 3 – Test with sample data**  
  Using a 5 MB CSV, I observed an average response time of 1.8 seconds and a cost of $0.06 per run.  
- **Step 4 – Integrate with client workflow**  
  I wrapped the agent in a simple Flask API, exposing two endpoints: `/run` (accepts a URL, returns the JSON report) and `/download` (streams the cleaned CSV). The agency accessed the API via their internal dashboard, eliminating the need for a developer on their side.

**Pricing and delivery**  
I charge a flat fee of $150 per agent run, which translates to roughly $0.50 per 1,000 tokens after accounting for the model cost. For a typical project that requires three runs (initial cleaning, metric generation, final review), the total billed amount is about $450. Delivery is immediate; the client receives the JSON and CSV files via secure download links.

**One honest limitation**  
The main trade‑off is the need for ongoing supervision. While the agent reliably handles well‑structured CSVs, it can hallucinate column names or misinterpret malformed rows, producing brittle code that requires a human to review the output before the client signs off. This extra review step adds roughly 30 minutes of manual work per project.

**Lessons learned**  
- Keep prompts short and goal‑oriented; excess detail leads to wasted tokens and higher cost.  
- Pair the LLM with deterministic tools (e.g., pandas) so the agent’s reasoning is anchored in concrete code.  
- Offer a clear “review” phase in the contract; it sets realistic expectations and protects both parties from unexpected rework.

By following these concrete steps, I have turned a single AI agent into a repeatable freelance service that commands a solid hourly rate while maintaining a manageable workload. The approach scales: the same agent can be repurposed for log parsing, simple report generation, or even basic code scaffolding, allowing me to diversify my offerings without reinventing the technical foundation.
