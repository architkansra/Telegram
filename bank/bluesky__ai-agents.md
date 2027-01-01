# AI agents

# I Let an AI Agent Draft My Cold Outreach

I built an agent that watches a Google Sheet for new leads, writes a personalized first email in Gmail, and logs the result. The stack is n8n for the workflow, OpenAI’s Assistant API for the writing, and a simple sheet with columns for name, company, website, and status.

Here is the exact flow I use.

**Step 1: Trigger.** A new row appears in the sheet. n8n pulls the row data and sends the lead’s name, company, and website to the assistant.

**Step 2: Research and draft.** The assistant browses the company site I provide, pulls two specific details (usually the pricing page and the about page), and writes a 90-word email. It references one detail from the site and one problem I help solve. It outputs a subject line and body.

**Step 3: Review and send.** The draft lands in a Gmail draft folder. I read it, change one sentence if needed, and hit send. The agent marks the row as “contacted” and records the timestamp.

I run this for about 20 leads per week. The agent writes roughly four to five emails per day. My reply rate on agent-drafted emails is around 22 percent, compared to 15 percent when I write cold emails from scratch by hand. The time I spend per lead dropped from 18 minutes to about three minutes.

The honest trade-off is that the agent occasionally invents details. It once claimed a company offered a free trial when their site only listed a demo, and I caught it only because I read the draft before sending. I never let it send automatically without my approval, and I would not use it for high-ticket outreach where a single wrong detail kills the deal.

If you copy this, start with a small list, read every draft, and treat the agent as a junior copywriter, not an autopilot.
