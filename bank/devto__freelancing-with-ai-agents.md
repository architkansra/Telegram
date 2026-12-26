# Freelancing with AI agents

# Freelancing with AI Agents

I started freelancing with AI agents after realizing that a well‑crafted prompt could replace several hours of repetitive coding. In my practice I rely on a stack that is both specific and reproducible.

**Tools and Setup**  
- **LangChain** for chaining prompts, data retrieval, and tool usage.  
- **GPT‑4** (or equivalent large language model) accessed through the OpenAI API, with a temperature setting of 0.2 for deterministic output.  
- **Python 3.11** as the primary language; I write most agent logic in a single file called `agent_workflow.py`.  
- **GitHub Actions** for continuous integration: a workflow that runs unit tests on every push and deploys the latest version to a cloud function.  
- **Notion** for client briefs, task boards, and invoicing; I keep a template page that lists scope, deliverables, and payment terms.  
- **Stripe** for invoicing and payment tracking; I generate a new payment link for each milestone.

**Workflow Steps**  
1. **Define the problem** – I write a concise brief in Notion, specifying the desired outcome, constraints, and any domain‑specific terminology.  
2. **Prompt design** – I create a base prompt that instructs the model to break the task into subtasks, request intermediate results, and verify each step against a set of criteria. I then iterate using a small test suite (pytest) to confirm that the prompt yields the expected structure.  
3. **Agent implementation** – In `agent_workflow.py` I instantiate a LangChain `Agent` with the base prompt, attach a `PythonTool` for executing code snippets, and link a `WebSearchTool` for up‑to‑date information when needed.  
4. **Execution and validation** – I run the agent locally, capture its output, and run automated checks (e.g., JSON schema validation, unit test assertions). If the output fails, I adjust the prompt or add a clarification step.  
5. **Delivery** – Once the agent produces the final artifact, I package it (e.g., a zip file or a Docker image), upload it to the client’s repository, and send a Stripe invoice for the agreed milestone.  

**Pricing and Time Management**  
I charge $55 per hour for the end‑to‑end service, which includes prompt engineering, agent testing, and client communication. On average I handle two to three projects per month, each requiring roughly 12 hours of active work plus 4–6 hours of prompt refinement. This schedule lets me maintain a steady income while keeping the workload manageable.

**Concrete Example**  
For a recent client who needed a data‑cleaning script that extracts metrics from PDFs, I:  
- Used the `PyPDF2` tool to read PDF pages,  
- Let the agent write a Python function that parses the tables,  
- Ran a unit test that verified the extracted numbers matched a manually verified sample,  
- Delivered a Jupyter notebook with comments, and  
- Invoiced $330 for the 6‑hour effort.

**Limitation and Trade‑off**  
The most significant trade‑off is the upfront investment in prompt engineering. Crafting a reliable prompt often takes as much time as the actual development work, and small wording changes can cause the agent to behave unpredictably. I mitigate this by version‑controlling prompt files in Git and by maintaining a library of tested prompt templates, but the initial effort remains a hidden cost that clients should be aware of.

**Why It Works**  
Because the agent handles repetitive sub‑tasks — data extraction, format conversion, basic validation —
