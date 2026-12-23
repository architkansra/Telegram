# Automation tips

# 3 Automation Habits That Saved Me ~4 Hours a Week

I used to copy-paste invoice data by hand. Now I don't.

**1. Trigger on the boring stuff first.** I started with one flow: new Gmail attachment with "invoice" in the subject → a Google Sheet row. Took 20 minutes to build. Saves roughly 30 minutes a week on its own.

**2. Keep a "manual fallback" column.** Every automation I build has a column or tag marking items that failed to process. I review that queue once a day. That's where about 80% of real bugs show up.

**3. Batch the human parts.** Automations that need my approval get collected into one daily digest. Approving a dozen items in four minutes beats reacting to a dozen pings scattered across the day.

**The trade-off:** early on I over-automated and broke a client report because I never tested empty fields. Now I always throw garbage data at a new flow before trusting it.

Tools I reach for: n8n self-hosted for anything complex, Zapier for quick one-offs, and the Notion API as my storage layer. Start with the single task that annoys you most every week. Automate just that. Expand only after it runs clean for a month.
