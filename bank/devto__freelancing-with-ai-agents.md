# Freelancing with AI agents

## Freelancing with AI Agents

I started freelancing with AI agents because I wanted a repeatable way to deliver high‑value work without spending countless hours on research and drafting. Below is the exact workflow I use, the tools I rely on, and the trade‑off I’ve learned to live with.

### Building the Toolset  

1. **Prompt library** – I keep a folder of prompt templates in a plain‑text markdown file. Each template is numbered (e.g., `001‑summarize‑article.md`) and includes placeholders like `{topic}` and `{length}`.  
2. **API client** – I write a short Python script that uses the `requests` library to call the OpenAI API. The script reads the prompt file, substitutes the placeholders, and returns the generated text.  
3. **Automation glue** – I connect the script to a Google Sheet with a Zapier webhook. When a client adds a new row (task description, required length, deadline), Zapier triggers the script and writes the output back to the sheet.  

All of these components are platform‑agnostic; you can replace the API provider or the spreadsheet tool, but the core idea stays the same: a deterministic pipeline that turns a client request into AI‑generated content.

### Finding and Onboarding Clients  

I list my services on three niche freelance boards that focus on tech writing and data‑driven marketing. My profile includes:

- A concise tagline: “AI‑augmented copy and analysis for SaaS startups.”  
- A portfolio of five sample pieces, each generated with a different prompt template and annotated with token usage and cost.  
- A clear price table: $75 per hour or $0.12 per word for draft‑only work, with a 20 % discount for retainer agreements of three months or more.

When a client messages me, I ask three concrete questions:

1. What is the exact deliverable (e.g., “500‑word blog post” or “30‑minute market analysis”)?  
2. What is the desired tone and any brand guidelines?  
3. What is the budget range for the project?

I use the answers to select the appropriate prompt template and to calculate an estimated token count, which I share up front. This transparency reduces back‑and‑forth and builds trust.

### Pricing and Profitability  

My hourly rate translates to roughly $0.12 per word after accounting for API costs. For a typical 800‑word blog post:

- Tokens required: ~1,200 (including prompt and output).  
- API cost (based on current rates): about $0.09.  
- My labor (estimated 6 hours): $450.  

Even after the API expense, the margin remains healthy, allowing me to stay competitive while covering overhead.

### Workflow in Practice  

1. **Client request lands in the Google Sheet.**  
2. **Zapier fires the Python script.** The script pulls the prompt, substitutes `{topic}` with the client’s subject, and runs the API call.  
3. **Result written back to the sheet.** I review the output, edit for brand voice, and send the draft to the client via email.  
4. **Feedback loop.** If revisions are needed, I adjust the prompt (e.g., add `{tone}` placeholder) and re‑run the script.  

Because the process is fully scripted, I can handle multiple clients simultaneously without manual copy‑pasting.

### One Honest Limitation  

The biggest trade‑off I’ve encountered is token‑based cost. High‑volume or deeply technical tasks require extensive context, which inflates token usage and can quickly erode profit margins. To mitigate this, I cap the amount of context I feed the model (usually no more than 2,000 tokens) and rely on iterative prompting, which adds a small amount of manual tweaking but keeps expenses predictable.

### Closing Thoughts  

Freelancing with AI agents isn’t a magic shortcut; it’s a disciplined system that blends prompt engineering, reliable tooling, and clear client communication. By standardizing the input‑output pipeline, I can deliver consistent quality at scale while maintaining a healthy bottom line. The only constant challenge is balancing token cost against the depth of insight the model can provide, and that balance is something I continually refine.
