# Automation tips

# Automation Tips That Actually Save Time

I used to copy‑paste form responses into Notion by hand — 15 minutes per entry, 20 entries a week. After a weekend of trial and error I built a three‑step Zapier workflow:

1. **Trigger** – New response in Google Forms.  
2. **Filter** – Only run when the “Status” field equals “Approved”.  
3. **Action** – Create a page in a Notion database, mapping each form field to a property.

The first run took 2 hours to configure, plus another hour debugging a date‑format mismatch. Since then the flow processes ~30 entries a month with zero manual clicks.  

**Key numbers**  
- Setup time: ~3 hours total.  
- Ongoing maintenance: <5 minutes per month (checking error logs).  
- Time saved: ~5 hours per month vs. manual entry.

**Tool stack**  
- Zapier (free tier covers 100 tasks/month).  
- Google Forms → Notion integration.  
- Optional: Make (formerly Integromat) for more complex branching, or n8n if you prefer self‑hosted.

**One honest trade‑off**  
The initial learning curve is steep if you’ve never mapped JSON payloads; expect to spend a couple of evenings reading webhook docs before the first reliable run. Once it’s stable, the ROI is immediate.
