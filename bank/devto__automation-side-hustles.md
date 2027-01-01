# Automation side hustles

# How I Built a Low-Maintenance Automation Side Hustle That Still Runs Months Later

I first stumbled into automation while trying to stop spending three hours every Friday night manually pulling numbers from three different spreadsheets and emailing them to a client. What started as a personal productivity hack turned into a small side business I’ve maintained for over two years with roughly four hours of work per month.

### The Starting Point
Every week, the same pattern repeated: export CSV from platform A, copy-paste into template B, fix formatting errors in C, hit send. I’d tracked the time out of frustration, not strategy. Roughly 156 hours a year on something that felt beneath my skill level. I decided to see if I could replace that block of time with a one-time setup, even if it took a weekend upfront.

### The Tool Stack I Chose
I avoided platform-specific ecosystems that change APIs or pricing models every year. Instead, I stuck with tools that have been stable for a decade or more:
- **Google Sheets** as the central hub (everyone has access, no licensing fees)
- **Apps Script** for the logic layer (I write the code once, it runs in the cloud)
- **Zapier’s free tier** for the initial triggers (I upgraded only after proving the workflow held up)

If you’re comfortable with a basic `for` loop or can follow a YouTube tutorial on trigger conditions, this stack is accessible without a computer science degree.

### Concrete Steps I Followed
1. **List the exact inputs and outputs.** I opened the three spreadsheets, noted the columns I needed, and wrote down the exact email body the client expected.
2. **Build a "master" sheet.** I created one sheet that looked exactly like the final deliverable. Everything else fed into it.
3. **Write the script.** I used a simple `function pullAndEmail()` that:
   - Pulled the latest rows from each source
   - Matched IDs to avoid duplicates
   - Generated a PDF snapshot using `SpreadsheetApp.getActive().getSheetByName('Data').getRange(...).activate().getAsMimeType('application/pdf')`
   - Sent the email via Gmail API with a timestamped subject line
4. **Set the trigger.** I scheduled it to run every Monday at 7 AM. The client received the report before their Monday morning standup. I never had to think about it again.
5. **Test, then hand off.** I ran it three weeks in a row, checked the client’s feedback, then sent them a short Loom video explaining how to pause or modify the trigger if they ever needed to.

The initial build took about a solid Saturday (roughly 6–7 hours). After that, the only “maintenance” was checking the email inbox once a month to confirm delivery.

### What It Looks Like Now
I now offer this same setup to other freelancers and small agency owners who hate the “data wrangling” part of their week. My typical engagement is:
- A 2-hour discovery call to map their exact inputs/outputs
- A 1-day build window (I charge a flat fee because the scope is predictable once the map is done)
- One follow-up week of tweaks, then hand-off with a short video walkthrough

Clients typically save 8–12 hours a month after the handoff. I charge a recurring retainer of $150/month for the “set it and forget it” peace of mind, which works out to roughly $20–$25 per hour of client time reclaimed—without them needing to learn scripting themselves.

### The Honest Trade-Off
The upfront time investment is real. If you’re looking for something that pays off in a single afternoon, this isn’t it. The value compounds over
