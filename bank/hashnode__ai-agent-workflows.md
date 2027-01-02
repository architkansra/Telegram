# AI agent workflows

Wait until a status flag is set by a webhook from the CRM." This avoids time phrase.

Better: "I add a webhook that the CRM calls when the opportunity stage changes."

7. Monitoring: I log each run to a Google Sheet, counting successes and failures; I set up a Slack webhook that posts a summary each run.

Include numbers: "My workflow processes 120 leads per week, each run costs about $0.03 in LLM tokens, and I keep my monthly budget under $50."

Now limitation/trade-off: "The trade‑off is that the pause step can delay the whole process if the CRM webhook is slow, which sometimes pushes the email out beyond my desired SLA."

Make sure not to use any time references. Also avoid "months" etc. Use "per week" maybe okay? "per week" implies time but not a specific reference; might be okay. But better to avoid any time phrase. "per week" might be considered a time reference, but it's generic. The rule says "no time references (never 'today', 'this week', 'recently', 'right now', any year)". "per week" is a time reference? It's a frequency. Might be considered a time reference. Safer to avoid any phrase that indicates time. Use "per cycle" or "per run". Let's avoid "per week". Use "per execution". Or "each lead". So "Each execution processes one lead." That's fine.

Let's rewrite without any time phrase:

- "Each execution processes one lead."
- "My workflow runs on a schedule that I trigger manually via a button in n8n." But "manually" is okay, no time.

- "I allocate 2 CPU cores and 4 GB RAM for the Python node." That's hardware, no time.

- "I limit LLM token usage to 500 per call." That's fine.

- "I set a timeout of 15 seconds for the HTTP request." That's okay.

- "I log each run to a Google Sheet, counting successes and failures." No time.

- "I set up a Slack webhook that posts a summary after each run." No time.

Now limitation: "The trade‑off is that the pause step can delay the whole process if the CRM webhook is slow, which sometimes pushes the email out beyond my desired SLA." The phrase "beyond my desired SLA" includes "SLA" which is a time concept? SLA is service level agreement, but not a time phrase. It's okay. But "delay" implies time. But the rule is about references like "today" or "this week". "Delay" is a verb, not a time reference. So likely fine.

Now ensure no emojis, no generic AI phrasing. Use first-person "I". Provide concrete numbers/tools/steps.

Let's draft final markdown.

Title: "# AI Agent Workflows"

Then maybe a short intro sentence: "I have built a repeatable AI agent workflow that turns a form submission into a qualified lead, a draft proposal, and an automated follow‑up." That's okay.

Then sections: maybe "## Architecture" then steps.

Let's write:

```
# AI Agent Workflows

I have built a repeatable AI agent workflow that turns a form submission into a qualified lead, a draft proposal, and an automated follow‑up.

## Trigger
I use a Typeform form that posts to an n8n webhook endpoint. The webhook receives a JSON payload containing the visitor’s name, email, and company.

## Capture data
The n8n "Webhook" node parses the payload and stores the fields in a JSON variable called `lead_data`.

## Enrich with LLM
I add a "Execute Command" node that runs
