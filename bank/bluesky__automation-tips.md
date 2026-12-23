# Automation tips

# Automation tips that actually save time

I've spent the last three years automating boring work, and most of what I tried was garbage. Here's what actually stuck.

**1. Start with a two-minute rule audit**
Before automating anything, list every task you do weekly. Anything under two minutes, ignore. Anything 5–30 minutes, automate first. The big wins live in the middle.

**2. Zapier for plumbing, n8n for logic**
Zapier when I want zero maintenance and don't care about cost. n8n when I need branches, loops, or self-hosting. I run n8n on a $5/month VPS for about 40 workflows.

**3. CSV + cron beats fancy tools for data syncs**
I spent $40/month on a sync tool before realizing a nightly cron job with a Python script and a CSV moved the same data in 0.3 seconds. Boring wins.

**4. Name everything like a lawyer**
Workflow names like "sync_leads_to_sheet_v3_FINAL" saved me hours of debugging. Future-you will thank present-you.

**5. The honest limitation**
Automation breaks silently. I check every workflow's last-run timestamp weekly in a Notion dashboard. If I skipped that, three dead automations would still be "running" in my head.

Pick one task this week. Automate it badly. Fix it next week. That's the whole game.
