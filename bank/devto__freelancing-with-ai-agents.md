# Freelancing with AI agents

# Freelancing With AI Agents: How I Priced and Delivered Client Work

I stopped charging by the hour for research briefs after I built an agent that scraped three competitor sites, summarized their pricing pages, and drafted a comparison table before I opened my inbox. That shift changed how I estimate projects, how I talk to clients, and which tools I keep in my daily stack.

Here is how I run freelance engagements with AI agents, the exact tools I use, and the one trade-off I cannot ignore.

## What an agent means in my practice

I distinguish between a chatbot and an agent. A chatbot answers a question. An agent takes a goal, breaks it into steps, uses tools to complete those steps, and reports back. For client work, I treat agents as junior researchers who can work overnight but still need a senior editor before anything goes live.

The types of tasks I delegate to agents:
- Competitive research and summary tables
- First drafts of product descriptions or SEO outlines
- Lead-list enrichment from public directories
- Code scaffolding for simple landing pages or email templates

I never let an agent send a deliverable directly to a client. My name is on the invoice, so my review is non-negotiable.

## The stack I actually use

I keep the stack small so I do not spend billable time maintaining plumbing.

- **n8n**: workflow orchestration between APIs
- **OpenAI API**: reasoning and drafting
- **Serper.dev**: web search results
- **Pinecone**: vector storage for client-specific context
- **Notion**: where final drafts live before client delivery
- **GitHub**: version control for any code the agent writes

Total monthly tooling cost runs between $80 and $150 depending on API usage. I treat that as overhead and factor it into project pricing.

## A repeatable client workflow

When a client hires me for a content or research project, I follow the same five steps.

**Step 1: Define the output, not the task.**  
Instead of saying "research competitors," I write: "Deliver a Notion page with five competitor names, their top three pricing tiers, and one differentiator per competitor." The agent needs a concrete destination.

**Step 2: Feed it source material.**  
I give the agent a list of URLs, a PDF brief, or a CSV of customer reviews. I do not ask it to browse the open web without guardrails; that is where hallucinations multiply.

**Step 3: Run the agent in n8n.**  
A typical workflow looks like this:
1. HTTP request to fetch page HTML
2. Extract text with a readability node
3. Send text to OpenAI with a structured prompt
4. Save structured JSON to Pinecone
5. Write formatted markdown to Notion

**Step 4: Human review pass.**  
I open the Notion page and check every number, every quote, and every claim. I rewrite introductions and conclusions myself. This usually takes 60 to 90 minutes for a brief that would have taken me four to six hours to produce from scratch.

**Step 5: Deliver and document.**  
I share the Notion page with the client and keep the n8n execution history for my own reference. If the client asks for revisions, I adjust the prompt and rerun the workflow rather than starting over.

## Pricing math that worked for me

I used to bill $100 per hour. A research brief took roughly five hours, so I quoted $500.

With an agent, the same brief takes me about two hours of setup and review. I now quote $600 flat. The client pays for the outcome, not my keystrokes, and I earn more per hour while delivering faster
