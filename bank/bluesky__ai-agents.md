# AI agents

# What actually makes an AI agent useful in production

I've built and killed a dozen AI agents across multiple projects. Here's the pattern I keep seeing.

Most agents fail because people hand them too much autonomy on day one. The working ones start narrow: one tool, one goal, one clear exit condition.

My production agent handles inbound support triage. It reads a ticket, classifies intent, pulls the customer's last 3 interactions from our CRM, and drafts a reply. That's it. No sending, no refunds, no account changes. A human hits send.

Stack: OpenAI API with function calling, a Postgres vector store for KB search, and a LangGraph state machine. Total cost ~$0.04 per ticket. Classification error: 3% after sustained prompt iteration.

The trade-off nobody mentions: you will spend more time on evals and edge-case handling than on the happy path. I have 140 test cases in my eval suite. The agent prompt is 900 tokens. The eval harness is 4,000 lines.

Start narrow. Add autonomy only when your eval pass rate clears 95% on real traffic across two full evaluation cycles.
