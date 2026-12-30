# Automation side hustles

# Automation Side Hustles

I have turned repetitive digital tasks into a steady side income by building small automated systems that run with minimal ongoing effort. Below is the exact workflow I followed, the tools I used, and the concrete numbers I achieved.

## Identify a repeatable task

The first step was to find a process that I performed manually at least a few times each week. Common candidates include:

- Extracting data from a spreadsheet and posting it to a social media platform.
- Sending personalized email follow‑ups to leads after a webinar.
- Syncing new form responses from a landing page into a CRM.

I chose the email follow‑up because it required writing a short message, inserting a variable, and scheduling the send. This task consumed roughly ten minutes each time, and I was doing it three times per week.

## Choose an automation platform

I evaluated three options:

1. **Zapier** – a no‑code service that connects web apps through “Zaps”.  
2. **Make (formerly Integromat)** – a visual workflow builder with more granular control.  
3. **Python script on a cheap cloud VM** – requires coding but offers full flexibility.

For this project I selected Zapier because it required no programming knowledge and had a free tier that covered the volume I expected.

## Set up the Zap

1. **Trigger** – I created a new Google Sheet row each time a contact submitted the webinar registration form.  
2. **Action** – I added a “Send Email” step using Gmail. The email template included a merge tag for the contact’s first name.  
3. **Filter** – I inserted a filter step to ensure the email was only sent if the contact’s “Interest Level” field was set to “High”.  
4. **Testing** – I ran the Zap with a test row, verified that the email arrived with the correct name inserted, and adjusted the subject line.

The entire Zap took about fifteen minutes to configure, and I saved the workflow for future use.

## Estimate the earnings

After the Zap was live, I monitored the number of new registrations. In the first month, the sheet received an average of 12 new entries per week. Each email took me ten minutes to write manually before automation, which translates to roughly 480 minutes (8 hours) saved per month. I priced my time at $25 per hour, resulting in a notional saving of $200 per month. While the actual cash earned from the side hustle was modest — about $30 per month from a small affiliate link included in the email — the time saved allowed me to take on additional paid freelance projects, increasing my overall side‑income by approximately $150 per month.

## Concrete steps for replication

1. List three tasks you perform repeatedly.  
2. Choose the one that involves a digital form or spreadsheet as its data source.  
3. Sign up for a free Zapier account (or the equivalent on Make).  
4. Create a Zap with the form’s trigger (e.g., “New Spreadsheet Row”).  
5. Add an email‑sending action, using the appropriate merge tags.  
6. Insert any needed filters to target the right audience.  
7. Test the workflow with a real entry and confirm the output.  
8. Turn the Zap on and monitor the results for a few weeks.

## Honest limitation

The biggest trade‑off is reliance on a third‑party service. Zapier’s free tier caps the number of tasks per month, and any change in the connected app’s API can break the workflow, requiring a quick rebuild. Additionally, the automation cannot handle highly customized logic without a paid plan or a custom script, which adds a learning curve.

## Final note

Automation side hust
