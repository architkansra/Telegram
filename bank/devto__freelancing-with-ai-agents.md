# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-offs

The first time I let an AI agent handle a client’s lead enrichment, it scraped 412 LinkedIn profiles before I caught it ignoring robots.txt. I killed the run, rebuilt the loop with a delay and a user-agent rotator, and delivered the list two days later. The client paid $1,800. My active time on the project was under five hours.

That is what freelancing with AI agents looks like for me. Not a hands-off money machine, but a force multiplier that shrinks delivery time and changes how I price.

## What I mean by “agent”

I do not mean a chatbot that answers questions. I mean a large language model wrapped in a loop with tool access: it can read a file, call an API, write code, browse a page, judge the result, and decide what to do next without me clicking “continue” at every step.

My stack is deliberately boring so I can debug it at 2 a.m. if a client is waiting:

- **Orchestration:** n8n for workflow logic, self-hosted on a small VPS.
- **LLM:** Anthropic Claude via API for reasoning, GPT-4 for quick classification tasks.
- **Browser automation:** Playwright with stealth plugins, run through Browserbase when I need remote execution.
- **Code editor:** Cursor, with the agent mode enabled for scaffolding and refactoring.
- **Storage:** PostgreSQL for structured outputs, Supabase for the client-facing dashboard when I build one.

## My project workflow

### 1. Discovery and brief generation

When a client fills out my intake form, an n8n workflow triggers. It feeds their answers and any attached documents into Claude with a prompt that extracts:

- The core deliverable
- Ambiguities I need to clarify
- A suggested tech stack
- A rough hour estimate

I review the output, edit the ambiguities, and send a refined brief back to the client. This cuts my discovery calls from two or three down to one.

### 2. Scoping and pricing

I used to price by the hour. Now I price by outcome because agents compress execution time. If a project would have taken me 40 hours manually and now takes 12 hours with agent oversight, charging 40 hours at my old rate leaves money on the table and punishes me for getting faster.

I calculate a project fee based on value to the client, then internally budget my agent-assisted hours. If the agent does 70 percent of the drafting and I do 30 percent of the review and integration, I still charge for the full project value, not just my active minutes.

### 3. Execution

This is where the agent does the heavy lifting. A concrete example: a client needed 800 e-commerce product descriptions rewritten for SEO, with consistent formatting and keyword placement.

I wrote a Python script in Cursor that:
1. Pulls raw product data from the client’s CSV export.
2. Sends each row to Claude with style rules and forbidden phrases.
3. Validates the output against a regex checklist (word count, keyword presence, no hallucinated specs).
4. Logs failures to a separate sheet for manual review.

The script ran overnight. In the morning, 742 descriptions passed validation. I spent two hours fixing the remaining 58 by hand and one hour formatting the final delivery.

### 4. Quality assurance

I never send raw agent output to a client. Every deliverable passes through a human review step. For code, that means I read the diff and run the test suite. For content, I read a random sample and spot-check facts against the source. For data, I run row-count and null-value checks.

If the error rate is above 5
