# AI agents

# How I Run AI Agents to Earn Online Without Watching a Screen

I use AI agents to handle repeatable online tasks that used to eat my mornings. Not chatbots that answer questions—agents that log in, scrape data, fill forms, and move money between accounts.

My stack costs about $90 a month: n8n for workflow logic, Anthropic’s Claude for reasoning, Browserbase for headless browser control, and Stripe for payouts. I run three agents.

Agent one monitors vendor price feeds every six hours. When a margin hits 18%, it drafts a purchase order. I get a notification and click approve. Agent two handles customer onboarding: it pulls new Stripe customers, verifies their email domain against a blocklist, and sends welcome credentials via SendGrid. Agent three watches my support inbox, tags tickets by intent, and drafts replies. I edit and send.

Setup took two weekends. The trick is giving agents read-only access wherever possible and requiring human confirmation before any write action—especially payments.

The honest trade-off: agents break when websites change their layout. I spend roughly two hours a month fixing selectors and updating API schemas. If you want fully passive income, this isn’t it. It’s semi-automated income that still needs a mechanic.
