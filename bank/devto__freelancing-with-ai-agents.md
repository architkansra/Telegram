# Freelancing with AI agents

# Freelancing with AI Agents

I started freelancing with AI agents by treating them as a co‑worker rather than a tool. The first step was to define a narrow service I could deliver reliably: generating SEO‑optimized blog outlines for small businesses. I chose a stack that was both free to experiment with and easy to integrate into a client workflow.

## Build the agent framework  

1. **Prompt design** – I wrote a base prompt that instructed the model to outline a 1,200‑word article in five sections, each with a target keyword density of 1 %. The prompt included a clear format example and a list of prohibited phrases to avoid.  
2. **Framework** – I used LangChain to chain the prompt with a retrieval component that pulled the latest client brief from a Notion page. This kept the context up‑to‑date without manual copy‑pasting.  
3. **API access** – I connected the chain to the OpenAI GPT‑4 API, setting a maximum token limit of 800 per request to control cost. My average monthly spend on API usage was roughly $15, with about 300 calls made.  
4. **Testing** – I created a sandbox environment on GitHub Codespaces. Over three days I ran 20 test prompts, logging the output length, token count, and a manual quality score (1‑5). The average score was 4.2, indicating consistent relevance.

## Acquire the first client  

I posted a concise service description on a niche freelance board, highlighting the deliverable (outline + keyword list) and the turnaround time (48 hours). Within a week I received three inquiries and secured a contract for $250 per outline. The client required two revisions, which I handled by re‑running the agent with an updated prompt that included the revision notes.

## Pricing and workflow  

- **Rate:** $30 per hour of client‑facing work, which translates to roughly $75 per outline after accounting for agent time.  
- **Automation:** I set up a Zapier workflow that triggered a GitHub Action when a new Notion entry was added. The action called the API, stored the response in a Google Sheet, and sent a notification to the client’s email. This reduced manual steps from three to one.  
- **Time management:** On average I spent 2 hours on prompt refinement, 1 hour reviewing the agent’s output, and 30 minutes on client communication per project.

## One honest limitation  

The trade‑off I’ve observed is the need for human verification. The agent can generate plausible outlines that contain factual errors or outdated statistics. I allocate roughly 20 % of the total project time to fact‑checking and editing, which adds a hidden cost but preserves credibility. Ignoring this step risks losing repeat business, so the limitation is a necessary part of the workflow.

## Scaling the service  

To handle higher volume, I duplicated the agent chain for different niches (e.g., tech product descriptions, legal brief summaries). Each duplicate required its own prompt set and a small adjustment to the retrieval component. This modular approach let me onboard additional clients without redesigning the entire system.

## Key takeaways  

- Define a narrow deliverable that the AI can produce with high consistency.  
- Use a framework like LangChain to keep prompts, context, and API calls organized.  
- Set clear token and cost limits to avoid surprise expenses.  
- Automate the handoff between client input and agent execution.  
- Budget time for manual verification; it is the most reliable safeguard against AI hallucinations.  

Freelancing with AI agents feels like having a junior teammate that never sleeps. The concrete steps above have let me maintain steady income while keeping the work enjoyable and scalable.
