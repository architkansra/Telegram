# Zero-cost automation

# Zero-Cost Automation: How I Run 14 Workflows Without Paying for Zapier

I've been automating parts of my freelance workflow for about three years, and for the first eighteen months I spent roughly $45/month on Zapier and IFTTT Pro combined. Then I actually counted which automations were worth paying for. The answer was: almost none of them. I migrated everything to free tools, and I now run fourteen active workflows that cost exactly zero dollars per month. Here's the stack, the trade-offs, and the one place where free breaks down.

## The Audit That Started It

When I sat down to review my automations, I had 22 zaps running. I categorized each one by trigger frequency and whether a delay would actually hurt me. The result: 14 workflows needed to run within a few minutes and never touched money. 6 were "nice to have" batch jobs. 2 were revenue-critical — invoice sending and payment reminders — and those I kept paid (more on that later).

The 14 free-eligible workflows fell into three buckets: lead capture and routing, content repurposing, and administrative housekeeping.

## Bucket One: Lead Capture and Routing

**Tool: Google Forms + Google Sheets + Apps Script**

I use a Google Form for project inquiries. The form writes to a Sheet. An Apps Script runs every 5 minutes (via time-driven trigger) and checks for new rows. If a new lead comes in, it formats a summary email and sends it to me via MailApp, and appends the lead to a Notion database via the Notion API.

The script is about 60 lines. The key function:

```javascript
function checkNewLeads() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Responses");
  const lastRow = sheet.getLastRow();
  const processed = PropertiesService.getScriptProperties().getProperty("lastProcessed") || 1;
  for (let i = parseInt(processed) + 1; i <= lastRow; i++) {
    const row = sheet.getRange(i, 1, 1, 7).getValues()[0];
    sendLeadEmail(row);
    appendToNotion(row);
  }
  PropertiesService.getScriptProperties().setProperty("lastProcessed", lastRow);
}
```

Free tier limits: Google Apps Script allows 90 minutes of execution time per day on consumer accounts. My script runs in under 3 seconds. That's roughly 1,800 runs per day of headroom. I've never hit the ceiling.

## Bucket Two: Content Repurposing

**Tools: n8n (self-hosted) + Buffer free tier**

I run a self-hosted n8n instance on a $0 Oracle Cloud Always Free VM. The VM has 1 OCPU and 1 GB RAM — modest, but n8n's idle footprint is around 200 MB. I keep the instance minimal: no other services on the box, swap file set to 2 GB.

My repurposing workflow works like this: when I publish a new post to my blog (webhook trigger), n8n pulls the post via RSS, uses a free-tier OpenAI API call to generate 3 tweet-length summaries and 1 LinkedIn post, then pushes them to Buffer's free tier (which allows 3 channels and 10 scheduled posts). Total monthly API cost: about $0.40 in OpenAI credits. I don't count that as "paid" because it's under a dollar, but if you're strict about zero-cost, you can swap in a local Ollama model on the same VM.

The n8n workflow has 8 nodes: RSS trigger, HTML extract, OpenAI, split out, Buffer (x3), plus error handling. Building it took about two hours including testing.

## Bucket Three: Administrative Housekeeping

**Tools: Make.com free tier + Cron**

Make.com's free plan gives you 1,000 operations per month. I use it for things that run weekly, not daily:

- Every Monday, fetch my calendar events for the week and create a summary note in Obsidian via the local REST API plugin. (14 operations per week ≈ 56/month.)
- Every Friday, compile a list of unpaid invoices from my tracking Sheet and send me a digest email. (1 operation.)
- Monthly: archive completed tasks in my Notion kanban by moving them to an "Archive" database. (About 40 operations.)

Total: roughly 120 operations per month. Well under the 1,000 limit. The trick is to batch aggressively and use filters so only relevant items consume operations.

## The Honest Limitation

Here's where free breaks down: reliability and speed guarantees. Apps Script's time-driven triggers can lag by up to 15 minutes during peak load. n8n on a free-tier VM occasionally restarts (Oracle reclaims idle resources). Make.com free tier doesn't support custom webhook retry logic, so if a webhook fails, the operation is just lost.

For my 14 workflows, a 15-minute delay or an occasional missed run is acceptable. For the 2 revenue-critical workflows — invoice sending and payment reminders — it isn't. A missed invoice reminder can mean a client paying 30 days late. I pay $20/month for those two alone. Everything else stays free.

## The Real Cost

The zero-cost stack isn't actually zero-cost in time. Setting up Apps Script, self-hosting n8n, and maintaining the Oracle VM took about 12 hours of initial work and roughly 30 minutes per month of maintenance. At my hourly rate, that's a real cost. But it's a sunk cost now — the marginal effort of adding a new workflow is maybe 20 minutes. And I'd rather spend time than money on infrastructure I'll use for years.

If you're starting from scratch, I'd recommend this order: start with Make.com's free tier for quick wins, move to Apps Script when you need Google-native integration, and only self-host n8n when you have 8+ workflows that Make can't handle within its operation limits. Skip the paid tiers until you've hit a wall that's actually costing you money or sleep.

The automation that saves you 2 hours a week is worth 12 hours of setup. The automation that saves you 15 minutes a week probably isn't. That's the filter I use now, and it's kept my automation stack lean and genuinely useful.
