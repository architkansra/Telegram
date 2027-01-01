# AI agents

# How I Run an AI Agent That Actually Does Work, Not Just Chat

I spent two weeks last year building agents that just talked back to me. Lots of clever outputs, zero completed tasks. Then I changed three things and now one agent handles about 60% of my inbound email triage and follow-up drafting. Here's what flipped it.

## The three changes

**1. Narrow the job to one verbs-worth of work.** My first agent had a system prompt that read like a job description: "You are a helpful assistant that reads emails, categorizes them, drafts replies, schedules follow-ups, and updates the CRM." It hallucinated categories and invented meeting times. I split it into single-purpose agents. The one that stuck does exactly this: read an inbound email, assign one of five labels (lead / client / vendor / admin / spam), and write a draft reply in my voice. Nothing else. Accuracy on labeling went from "maybe 60%" to "I trust it."

**2. Give it tools, not just text.** An agent with no tools is a chatbot. Mine has four tools: read_thread (full context, not just the latest message), search_contact (our Notion CRM), draft_reply (creates a draft, never sends), and log_action (writes what it did to a sheet). The critical detail: draft_reply does not send. I review every draft. The agent is not trusted with the send button, and that single decision is what made me willing to use it daily.

**3. Add a verification step.** After drafting, the agent runs a second pass: "Does this draft answer the question actually asked? Does it commit to anything I haven't approved?" If either check fails, it leaves the draft blank and flags the thread. About 15-20% of threads get flagged and I handle them manually. That's the honest cost.

## My stack

- Claude with tool use (function calling) as the brain
- A small Python script (~120 lines) polling Gmail every 10 minutes via the API
- Notion API for contact lookup
- Google Sheets for the action log
- Total cost: roughly $8-12/month in API calls at my volume (200-300 emails/week)

## The limitation I live with

The agent is bad at tone shifts. A client who is upset needs a reply that sounds like a person, not a polite machine, and the drafts it produces in those cases are technically correct and emotionally wrong. I've tried prompt engineering around it and it helped maybe 20%. So I now route anything with negative sentiment to a manual queue. The agent handles the routine 60%; the hard 40% still needs me. That's the trade-off I accept — and honestly, that's where the relationship with clients actually lives anyway.
