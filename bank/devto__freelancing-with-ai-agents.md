# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and Where It Fails

I do not use AI agents to write my articles. I use them to run the parts of my freelance business that used to eat my weekends.

The first agent I built handled new client inquiries. When someone booked a discovery call through Calendly, a webhook sent their intake answers to n8n. n8n passed those answers to an LLM, which drafted a reply email summarizing their project, my availability, and a rough price range. The draft landed in my Gmail inbox. I read it, changed two sentences, and hit send. Total admin time dropped from twenty minutes per inquiry to about ninety seconds.

## The stack I actually use

I keep the tool list short because every extra integration is something that can break.

- **n8n** for workflow automation
- **OpenAI API** (GPT-4) for drafting and summarization
- **Notion** as the client database
- **Gmail** for draft-only email (never send automatically)
- **Slack** for internal notifications
- **Stripe** for invoice drafts

A typical client onboarding flow looks like this:

```
Typeform submission → n8n webhook → LLM (draft project scope) → Notion (create client page) → Stripe (draft invoice) → Gmail (create draft email) → Slack (ping me)
```

I used to spend forty-five minutes manually writing scopes and invoicing after every sales call. Now the agent produces the first draft in under a minute. I review it, adjust the numbers, and send it. I can onboard
