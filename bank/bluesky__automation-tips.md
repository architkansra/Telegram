# Automation tips

# Automation Tips That Survived My First 100 Workflows

I built 100 automations before one survived a traffic spike. The difference wasn't the tool; it was four habits.

**1. Start with one trigger, one action.** My first Zapier flow had 14 steps and broke daily. Now I cap drafts at 2 nodes and add only after 7 clean runs.

**2. Log before you notify.** I send errors to a Google Sheet with timestamp, payload, and node name before any Slack ping. That single change cut my debugging time from 40 minutes to 6.

**3. Retry with backoff, not loops.** Make's default retry fired 3 times in 10 seconds and got my API key banned. I switched to 5, 30, and 300 seconds. Zero bans since.

**4. Name everything like a file path.** "sync_leads_hubspot_to_sheets_v2" beats "New Zap 47". Searchable names saved me during an outage.

One honest limitation: automation hides failure modes until volume. A flow that passes 5 test rows can still choke on 5,000. I now load-test with 10x expected volume before turning anything on.

Boring, but boring ships.
