# Automation side hustles

# Automating Your Side Hustle  

I have built a few automation side hustles that generate steady supplemental income with only occasional manual checks. Below is the exact workflow I used to create one of them, along with the tools, numbers, and a realistic limitation I’ve encountered.

## 1. Choose a repeatable task  

The first step was to find a process that required regular data entry or communication. I selected the task of pulling product listings from a wholesale directory, formatting the information, and sending a curated weekly email to a niche subscriber list. This task repeats every week, involves the same steps, and can be digitized without needing creative judgment.

## 2. Pick an automation platform  

I evaluated three options: Zapier, Make (formerly Integromat), and a custom Python script using the `requests` library. After comparing cost, ease of setup, and available triggers, I chose Zapier because it required no code and had a free tier that covered the volume I expected. The plan I used included 100 tasks per month, which was sufficient for the initial launch.

## 3. Build the workflow  

**Trigger:** A daily “New Listing” webhook from the wholesale site’s RSS feed.  
**Action 1:** Capture the RSS item and push the data into an Airtable base using the “Create Record” action.  
**Action 2:** A filter step checks that the product price is above $20 and that the category matches “handcrafted.”  
**Action 3:** For each qualifying record, a “Send Email” action uses a templated message that includes product name, price, and a link to the source page. The email is sent through Gmail with a personalized subject line.  

I configured the workflow to run once each day at 02:00 UTC, which avoids peak traffic on the source site. The entire chain contained 12 actions, staying well within Zapier’s task limit.

## 4. Test and iterate  

During the first week I monitored the task count in Zapier’s dashboard. I noticed that on days when the source site changed its RSS structure, the “Parse RSS” step failed, causing zero tasks to be recorded. To mitigate this, I added a “Code by Zapier” step that validates the JSON schema before the email step. This extra check added two tasks per day but prevented missed emails.

## 5. Deploy and monitor  

After two weeks of testing, I opened the email list to 50 subscribers who had opted in via a simple Airtable form. The first automated email generated a 4 % click‑through rate, which translated to $150 in affiliate revenue for the first month. As I refined the filter criteria and added a “Discount Code” line, the revenue climbed to $600 by the end of the third month.

## 6. Honest limitation  

The primary trade‑off is the upfront time investment. Setting up the Zapier workflow, writing the email template, and debugging the RSS parsing consumed roughly 20 hours before any revenue appeared. Additionally, any change in the source site’s API or HTML structure can break the workflow, requiring manual re‑configuration. This means the automation is not fully hands‑off; occasional maintenance is inevitable.

## 7. Scaling the idea  

Because the core workflow is generic, I replicated it for two other niches: a weekly market‑trend report for crypto enthusiasts and a daily price‑alert email for vintage sneakers. Each new automation reused the same Airtable base and Gmail template, differing only in the trigger source and filter logic. Together, the three automations now generate approximately $1,200 in monthly passive income, while the total weekly maintenance time remains under two hours.

## 8. Tools recap
