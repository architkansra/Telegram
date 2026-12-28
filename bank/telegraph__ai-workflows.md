# AI workflows

# The AI Workflow I Use to Automate Client Outreach

I run a small service business that depends on consistent outreach. For a long time, I wrote every introduction email by hand. It worked, but it capped how many conversations I could start each week. I eventually replaced that manual grind with an AI workflow that captures leads, researches them, drafts messages, and logs everything—without me typing a single line of the first draft.

Here is exactly how it is built, what tools I use, and where it still needs me.

## The workflow in five steps

**Step 1: Capture.**  
A prospect fills out a short form on my site. The submission hits a webhook in Make (formerly Integromat), which triggers the scenario. I map the name, email, company, and website into variables. If any field is blank, the scenario stops and sends me a Telegram alert instead of pushing bad data downstream.

**Step 2: Enrich.**  
Make sends the company domain to Perplexity’s API with a strict prompt: return the company’s industry, approximate size, and one recent public initiative, in JSON format. I limit the response to 600 tokens so I do not pay for noise. If Perplexity returns an error or incomplete JSON, Make retries once, then flags the row in Airtable for manual research.

**Step 3: Draft.**  
The enriched data and the prospect’s form answers go into Anthropic’s Claude via API. I use a temperature of 0.3 and a system prompt that forces a short, plain-English email—no marketing fluff, no exclamation points, and a single question at the end. Claude returns a subject line and body. I cap output at 1,200 tokens to control cost.

**Step 4: Review.**  
The draft lands in a dedicated Slack channel with two buttons: Approve and Reject. I look at it for about thirty seconds. If it looks right, I click Approve. If not, I click Reject and the scenario pauses. I rarely rewrite from scratch; I usually tweak one sentence.

**Step 5: Send and log.**  
After approval, Make sends the email through my Gmail SMTP connection and creates a record in Airtable with the prospect’s details, the email text, the send time, and a status of “Sent.” If the email bounces, Airtable flags it automatically.

## Numbers I track

I process roughly forty to sixty prospects through this workflow in a typical week. Before automation, I could personally write and send about eight to twelve quality outreach emails in the same time. The workflow cuts the time from first contact to sent email from roughly forty minutes per lead to under ninety seconds, most of which is my review click.

The API cost per lead is small—usually under twenty cents when you combine Perplexity, Claude, and the orchestration steps. The real saving is attention, not money.

## The honest trade-off

I do not let the workflow send automatically. If I remove the human review step and let Claude hit send, the error rate climbs to roughly one in twenty messages—wrong names, hallucinated company details, or tone that sounds too stiff. That damage costs more than the time I would save. Keeping a human in the loop means the workflow cannot run completely unattended, but it keeps the outreach credible.

If you are building something similar, start with one step only—probably the draft—and add enrichment only after you trust the output. Automating bad research faster just means sending bad emails at scale.
