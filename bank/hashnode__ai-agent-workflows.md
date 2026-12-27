# AI agent workflows

# Building a Stable AI Agent Workflow for Automated Online Earnings

I spent three months trying to let an AI agent place affiliate links without supervision. It cost me $47 in bad API calls before I settled on a workflow that actually stayed online.

Most people think an AI agent is just a chatbot with a goal. In practice, it is a loop: plan, act, observe, correct, repeat. For an automated online-earning system, that loop needs guardrails. If you remove human oversight entirely, the agent will eventually optimize for the wrong metric, invent prices, or post broken links.

Here is the workflow I run now, the stack I use, and where it still breaks.

## The workflow architecture

My system handles product research, content drafting, compliance checking, and publishing. It runs on a schedule and triggers off new items in a product feed.

The steps are:

1. **Ingestion.** A webhook fires when a new product enters the feed. The payload includes the product name, category, and merchant URL.
2. **Research agent.** An LLM queries a search API for recent reviews, specifications, and common complaints. It saves three source URLs and a one-paragraph summary to a database row.
3. **Drafting agent.** A second LLM writes a 400-word review using only the saved sources. It must include a pros section, a cons section, and a verdict.
4. **Compliance agent.** A third LLM reads the draft and flags any medical claims, guaranteed-income language, or unverified discount codes. If flagged, the draft goes to a rejection queue instead of publishing.
5. **Publisher agent.** If compliance passes, the system posts the review to a CMS via REST API and inserts the affiliate link with a tracking ID.
6. **Monitor agent.** Twenty-four hours after publishing, the system checks the click-through rate. If CTR is below 1 percent, the agent unpublishes the page and logs the reason.

Each step writes its output to Supabase so I can inspect the state if something fails. I use Pinecone to store product embeddings so the research agent does not re-scrape the same merchant page every time.

## Tools and specific steps

I use Python for the orchestration layer. LangGraph manages the state machine between agents because it lets me define explicit edges and retry logic. For scheduling and webhooks, I use n8n. The LLM calls go through OpenAI’s API. Search comes from Serper.dev. The CMS is WordPress, accessed through its JSON API.

A single full run looks like this in code terms:

```python
workflow = StateGraph(AgentState)
workflow.add_node("research", research_node)
workflow.add_node("draft", draft_node)
workflow.add_node("compliance", compliance_node)
workflow.add_node("publish", publish_node)
workflow.add_edge("research", "draft")
workflow.add_edge("draft", "compliance")
workflow.add_conditional_edges(
    "compliance",
    route_after_compliance,
    {"publish": "publish", "reject": END}
)
```

I set a maximum of three retries per node. If the compliance agent rejects a draft twice, the workflow pauses and sends me a Slack message. That pause rule saved me from publishing a review that included a 50 percent off code for a merchant that does not offer discounts.

## Numbers I actually track

- Cost per full workflow run: about $0.18 in tokens.
- First-pass success rate: 82 percent.
- Success after one automatic retry: 96 percent.
- Average latency per step: 4.2 seconds.
- Daily volume: 120 workflows.
- Human interventions per week: roughly four, mostly for compliance edge cases.

I keep the daily volume capped at
