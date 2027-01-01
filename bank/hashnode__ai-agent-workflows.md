# AI agent workflows

# AI Agent Workflows: A Practical Build Pattern

I spent three months debugging a single agent loop before I realized the problem wasn’t the model—it was the workflow. The agent could reason well enough, but it had no clear boundary between thinking and acting. It would call a search tool, ignore the result, call the same search tool again, and run up a token bill before I caught it. Once I replaced the free-form loop with a fixed workflow structure, the same model started producing reliable results at a fraction of the cost.

Here is the pattern I use, the tools I wire together, and the one trade-off I accept every time.

## What an agent workflow means to me

I do not think of an agent as a chatbot with extra steps. I think of it as a state machine that owns a goal, has access to tools, and transitions between nodes based on outcomes. A basic workflow I trust always contains these five nodes:

1. **Trigger** – an event starts the run (a form submission, an email, a scheduled check).
2. **Plan** – the model decides which tools to call and in what order.
3. **Act** – the system executes one tool call and captures the raw output.
4. **Observe** – a separate check validates whether the output is complete, accurate, or needs a retry.
5. **Respond** – the system delivers a final answer, a draft, or an escalation to a human.

If a node is missing, the agent tends to loop or hallucinate. If all five exist, the run has a natural exit condition.

## A concrete example: inbound lead research

I run this workflow whenever a new lead submits a contact form. The goal is to decide within ninety seconds whether the lead is worth a sales outreach, and if so, draft the first message.

- **Trigger**: Webhook from the form provider.
- **Plan**: The model queries three sources in parallel—company website, LinkedIn company page, and a business database.
- **Act**: A scraping tool pulls text from the website; a search API returns LinkedIn snippets; the database API returns firmographics.
- **Observe**: A validation step checks for a company domain, employee count range, and a decision-maker name. If any field is missing, the workflow retries once with a different search query.
- **Respond**: If all fields pass, the model drafts a personalized email and saves it to a draft folder. If not, it sends a Slack message to the sales team with the partial data.

The full run costs about $0.12 in API calls and completes in under two minutes. Before I added the Observe node, roughly one in four leads had a hallucinated job title in the outreach draft. After adding it, that dropped to nearly zero.

## The stack I actually use

I keep the stack small so I can debug it at 2 a.m. without guessing which abstraction layer broke.

- **Orchestration**: LangGraph or CrewAI, depending on whether I need fine-grained control over state transitions or a faster role-based setup.
- **Model**: GPT-4o-mini for planning and observation; GPT-4o only for the final response draft when tone matters.
- **Search and retrieval**: Tavily or Serper for web search; Pinecone or pgvector if I need to search internal documents.
- **Actions**: Playwright for browser-based scraping, Stripe API for billing checks, Slack webhook for alerts, and Gmail API for draft creation.
- **State**: PostgreSQL with a JSONB column to store the run history, tool inputs, and tool outputs for every execution.

## Steps to build your first workflow

**Step 1: Define the state schema.**  
Decide what information persists between nodes. For my lead workflow, the state includes `lead
