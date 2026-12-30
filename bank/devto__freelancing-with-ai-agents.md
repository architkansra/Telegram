# Freelancing with AI agents

# Freelancing with AI Agents

I start each engagement by clarifying the client’s goal, then I design an AI agent that can execute the required workflow without constant supervision.

**Step 1 – Choose a framework**  
I use LangChain because it provides modular components for prompt management, memory, and tool integration. My environment runs Python 3.11 with the latest stable packages.

**Step 2 – Build the prompt skeleton**  
I write a structured prompt that includes:
- A system role describing the agent’s purpose.  
- A user section containing the specific task description.  
- An “output format” directive that tells the model to return JSON with predefined keys (e.g., `result`, `error`).  

The prompt template contains roughly 120 tokens and is stored in a Notion page for version control.

**Step 3 – Add tooling**  
For data‑heavy tasks I attach a web‑scraping tool via the LangChain `RequestsTool`. I also connect a spreadsheet‑reading tool that uses the Google Sheets API, which lets the agent pull live data for reports.

**Step 4 – Test locally**  
I run a pytest suite that feeds 50 synthetic inputs and checks that the JSON output matches the schema 98 % of the time. Errors are logged to a GitHub repository for quick review.

**Step 5 – Deploy**  
The agent runs inside a Docker container on a Render service with 2 CPU cores and 4 GB RAM. I set up a simple HTTP endpoint that the client can call from Slack or directly from their internal dashboard.

**Step 6 – Invoice and track**  
I bill through Stripe, charging $60 per hour. For a typical project that requires 15 hours of setup and 10 hours of ongoing work, my total fee is $1,500. I log each hour in a Notion table that automatically calculates the subtotal and tax.

**Concrete numbers I rely on**  
- **Rate:** $60 / hour  
- **Setup time:** 15 hours per new agent  
- **Average weekly billable hours:** 10 hours  
- **Latency:** 200 ms per request on average  
- **Success rate on test suite:** 98 %  

**Limitation / trade‑off**  
The biggest trade‑off is the upfront investment in prompt engineering and testing. Building a reliable agent can take 10–20 hours before I can bill the client, which temporarily reduces my hourly earnings. Once the agent is stable, the ongoing work is faster, but the initial effort is a real cost that I must factor into every quote.
