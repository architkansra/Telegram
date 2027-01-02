# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice centered on AI agents, and I want to share the exact workflow that lets me deliver consistent results without relying on fluctuating human bandwidth.

**Defining the scope**  
My typical client request falls into three categories: content generation, data extraction, and workflow automation. I ask the client to describe the desired output in a short brief, then I translate that brief into a prompt template that is 120 tokens long. This template includes the role (e.g., “You are a concise technical writer”), the context (a list of bullet points supplied by the client), and the output format (markdown with a maximum of 300 words).  

**Building the agent**  
I use LangChain as the core framework. First, I create a chain that pulls relevant documents from a local vector database built with Chroma. The vector store contains the client’s style guide and past deliverables, which the agent can query to stay on brand. Next, I attach a Python script that formats the agent’s response into a JSON payload. The script runs on a modest laptop with 16 GB RAM and a 512 GB SSD, keeping costs low.  

**Automation and delivery**  
Once the agent produces the JSON, I connect it to a Google Sheet via Zapier. The sheet logs each project’s ID, the prompt used, and the final word count. Zapier also triggers an email template that attaches the finished file and includes a brief summary. I have set up a filter that only sends the email when the word count is within ±5 % of the target, preventing over‑delivery that could eat into profit margins.  

**Pricing and workflow**  
I charge a flat fee of $45 per hour of client‑facing work, which translates to roughly $270 for a typical 6‑hour project. My process takes about 2 hours of setup (prompt engineering, vector indexing) followed by 1–2 hours of client review and revisions. Across a typical month, I complete five projects, generating an income of about $1,350 before expenses.  

**Tools I rely on**  
- **LangChain** for chaining prompts and external calls  
- **Chroma** for local vector storage (no cloud fees)  
- **Zapier** for automated email and spreadsheet updates  
- **Google Docs** for collaborative editing when needed  
- **Python 3.11** for custom scripts  

**One honest limitation**  
The biggest trade‑off is the upfront investment in prompt engineering. Crafting a reliable prompt can require 10–15 hours of trial and error, and any change in the client’s brief forces me to revisit that work. While the agent reduces the amount of manual typing, the time spent fine‑tuning the prompt often cuts into billable hours, meaning I must balance the efficiency gains against the need for continuous prompt maintenance.  

Overall, freelancing with AI agents lets me scale my output without hiring additional staff, and the concrete steps above have proven reliable across many engagements. The system is repeatable, the tools are inexpensive, and the only real constraint is the initial effort required to make the agent behave exactly as the client expects.
