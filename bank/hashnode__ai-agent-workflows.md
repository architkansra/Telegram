# AI agent workflows

# Building Deterministic AI Agent Workflows That Actually Run

I spent three months debugging a single AI agent workflow before I realized the problem wasn’t the model—it was the lack of a boundary around what the agent could touch.

An AI agent workflow is not just a chatbot with extra steps. It is a loop where a large language model decides which tools to call, when to call them, and how to recover when a call fails. The model drives the process, but your code owns the guardrails.

Here is the workflow I run in production for turning raw source material into a published draft. It uses five distinct agent roles, and it has run hundreds of times without human intervention.

## The workflow architecture

1. **Ingestion**  
   A URL or document hits a webhook. The system extracts text and splits it into chunks of roughly 500 tokens each.

2. **Planner agent**  
   Reads the source material and outputs three to five sub-questions that need answering before a draft can be written. I constrain this agent to JSON output so the next step can parse it reliably.

3. **Research agent**  
   For each sub-question, it calls a search API, scrapes the top three results, and stores relevant passages in a vector database. It is allowed a maximum of four tool calls per sub-question to prevent runaway loops.

4. **Writer agent**  
   Pulls the top-ranked passages from the vector store and writes an outline, then a first draft of about 800 words. It must cite at least two sources per major claim.

5. **Reviewer agent**  
   Checks the draft against a rubric: factual consistency with sources, tone, and length. It returns either `approved` or a list of two to three specific fixes.

6. **Human gate**  
   If the reviewer flags issues, the draft goes to a Slack channel where I click approve or request changes. If approved, it pushes to the CMS automatically.

## Concrete stack and numbers

I use LangGraph to orchestrate the state machine, OpenAI’s GPT-4 for reasoning, Serper for search, Pinecone for vector memory, and n8n for the webhook and Slack integration.

Typical run metrics:
- **Agents:** 5
- **Average runtime:** 90 seconds
- **Cost per run:** roughly $0.42
- **Auto-approval rate:** about 70%

The remaining 30 percent stop at the human gate, which is by design. I do not want an agent publishing without a person checking the citations first.

## The loop that matters

Most people focus on the prompt. I focus on the error handling. If the search API returns nothing, the research agent should rewrite the query once and retry. If the vector store returns low-similarity chunks, the writer agent should say it lacks context instead of hallucinating sources. Those retries and fallbacks are what separate a demo from a workflow you can trust overnight.

## The honest trade-off

You trade predictability for flexibility. Because the LLM chooses the tool sequence, the same input can produce a different path through the workflow on different runs. That makes debugging harder and means you cannot guarantee identical output every time. If your use case requires strict, audit-ready reproducibility, a hard-coded script is safer than an agent.

Start small. Pick one repetitive task, give an agent exactly two tools, and watch where it gets stuck. That stuck point is where your real workflow begins.
