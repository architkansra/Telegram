# AI workflows

## My Reliable AI Workflow for Content Creation

I rely on a repeatable AI workflow that turns a vague idea into a polished article without sacrificing quality. The process is built around a handful of concrete steps, specific tools, and measurable inputs and outputs.

**1. Define the objective (5 minutes)**  
I write a one‑sentence goal in a plain‑text file. For example, “Explain how renewable energy storage improves grid stability.” This keeps the scope tight and prevents drift.

**2. Draft three prompt variations (7 minutes)**  
Using a Python script, I generate three distinct prompts that target the same goal from different angles:

- Prompt A: “Summarize the technical benefits of lithium‑ion battery storage for grid frequency regulation.”  
- Prompt B: “Compare lithium‑ion storage with flow batteries regarding scalability and cost.”  
- Prompt C: “List five actionable steps a utility manager can take to integrate battery storage into existing infrastructure.”

I keep each prompt under 150 words to stay within token limits.

**3. Run inference (2 minutes per 500 words)**  
I call the OpenAI GPT‑4 API with a temperature of 0.7 and a maximum token count of 2048. The service returns roughly 1500 words per minute on my 1‑TB SSD‑backed workstation, which is equipped with 2 CPU cores and 16 GB RAM. I store each response in a local folder named after the prompt label.

**4. Initial review and selection (10 minutes)**  
I open the three drafts in VS Code and score each on relevance, depth, and readability using a simple 1‑5 rubric. I typically select the highest‑scoring draft (average score ≥ 4) and discard the others.

**5. Manual editing (30 minutes)**  
Even the best AI output needs human refinement. I edit for flow, factual accuracy, and style, aiming for a 10 % reduction in word count while preserving key points. This step consumes about 30 minutes for a 1500‑word article.

**6. Fact‑checking and citation insertion (15 minutes)**  
I run a Python script that queries a local Pinecone vector store for relevant scholarly articles, then inserts concise citations in Chicago style. The script flags any claim without a matching source, prompting a quick verification step.

**7. Publish preparation (5 minutes)**  
I export the edited text to a Google Docs file via the Google Docs API, set the sharing permissions to “Anyone with the link can comment,” and add the final headline and meta description.

**Tools and numbers at a glance**

- **Language model:** OpenAI GPT‑4 (API version 2023‑03)  
- **Scripting language:** Python 3.11  
- **Orchestration:** LangChain library for prompt management  
- **Vector store:** Pinecone (index size ≈ 500 k vectors)  
- **Hardware:** 1 TB NVMe SSD, 16 GB RAM, 2 CPU cores, optional RTX 3080 GPU for faster inference (used only for batch jobs)  
- **Output metrics:** 1500 words per minute, 3 drafts, 1 final article of 1200 words after editing  

**Honest limitation / trade‑off**

The primary trade‑off is the time spent on manual editing. While the AI can generate a full draft in under five minutes, achieving publish‑ready prose typically requires 30–40 % additional effort. This
