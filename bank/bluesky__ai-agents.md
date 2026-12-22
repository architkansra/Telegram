# AI agents

# The AI Agent That Actually Earned Its Keep

I spent three weeks building an AI agent that could triage customer support tickets. Not a chatbot. An agent that reads the ticket, pulls the customer's order history from Shopify, checks shipping status via the carrier API, drafts a response, and either sends it (for routine stuff) or escalates with a summary (for anything weird).

Here's what actually mattered:

**The boring part was the hardest.** Getting the agent to *not* respond was 80% of the work. I had it auto-reply to everything for two days and it confidently told a customer their package was "in transit" when it had actually been returned to sender. So I built a confidence threshold: if any of three signals are ambiguous (order status unclear, customer sentiment negative, or issue involves refund over $50), it routes to a human. That single rule cut error rate from 12% to under 1%.

**Tool design > prompt design.** I spent a week on the system prompt and got mediocre results. Then I spent two days rewriting the tool descriptions — being specific about what each API returns, what null values mean, when to retry — and accuracy jumped more than any prompt tweak ever did.

**The honest limitation:** It still fumbles edge cases where the customer describes a problem in slang or misspelled product names. I added a fuzzy product matcher, but it's maybe 85% reliable. For now, those go to humans.

If you're building an agent, start with the escalation logic. The agent's job isn't to answer everything — it's to answer the right things and know when it shouldn't.
