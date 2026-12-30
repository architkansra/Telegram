# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and What It Actually Costs

The first proposal my AI agent sent to a client was for a $2,400 website audit. I was sitting at my kitchen table watching the Slack notification arrive, waiting to see if the client would reply thinking a human had written it. They did. We closed the deal two days later.

I run a solo freelance business doing technical SEO and website migrations. Before I added an agent to my workflow, I spent roughly ten hours every week just triaging inbound emails, scoping projects, and writing proposals. Most of that time went to inquiries that never turned into paid work. I built an agent to handle the front end of my sales process so I could spend more time on billable client work and less time on admin.

Here is the exact setup I use, what it costs, and where it still falls short.

## The workflow

My agent lives on a $6-per-month virtual private server running n8n. It connects to my Gmail inbox, a Google Sheet that lists my services and pricing, and Slack. When a new inquiry arrives, this is what happens:

1. **Trigger.** n8n watches for new emails in a dedicated Gmail label called `inquiries`.
2. **Extraction.** The email body and any attachments are sent to an LLM API with a prompt that pulls out the client's budget, timeline, tech stack, and scope of work.
3. **Qualification.** The agent compares those details against my service sheet. If the request is outside what I do—for example, a request for social media management—it sends a polite decline and stops.
4. **Pricing.** For valid inquiries, the agent calculates a price range using my base rates plus a complexity multiplier. A standard migration starts at $1,800; enterprise migrations with custom staging environments start at $4,500.
5. **Drafting.** The agent writes a proposal in Google Docs using a template I created. It includes a cover note, deliverables, timeline, and payment terms (50% upfront, 50% on delivery).
6. **Review.** The draft lands in a private Slack channel with an approve button. I read it, make changes if needed, and click approve.
7. **Delivery.** Once approved, the agent sends the proposal from my email address and creates a Trello card with the client details.

The whole process takes under ten minutes from inbound email to sent proposal. I used to spend forty-five minutes on that same sequence manually.

## Numbers that matter

- **Volume:** I receive between twelve and twenty inbound inquiries per month. The agent now triages about 80% of them without me touching the email.
- **Time saved:** I went from roughly twelve hours per week on proposals and admin to about four hours per week, mostly just reviewing agent drafts.
- **API costs:** I spend roughly $35 to $50 per month on LLM tokens, depending on how complex the inquiries are.
- **Response time:** Clients get a first reply in under ten minutes instead of the six to twelve hours it took when I was managing everything manually.

## Pricing strategy with an agent

I do not let the agent quote a single fixed price. It always sends a range, and I retain final approval before anything goes to a client. This matters because a range protects me if the client's brief is vague. If a client says they need a "website move" but doesn't mention a custom checkout integration, the agent quotes the low end of the range. I review the draft, spot the missing detail, and adjust upward before sending.

I also use the agent to follow up. If a proposal sits unread for four days, the agent sends a short check-in email. That single automation has recovered at least
