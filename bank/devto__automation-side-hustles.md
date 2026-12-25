# Automation side hustles

# Automation Side Hustles

I have turned repetitive tasks into a reliable source of extra income by building small automated workflows that run in the background. Below is a step‑by‑step outline of the system I use, the tools I rely on, and the concrete numbers that show what’s possible.

## 1. Spot a repeatable task  
The first thing I did was list every manual action I performed more than ten times a week. One recurring need was generating a summary PDF for each completed project and emailing it to the client. That task took roughly 15 minutes per project and required me to copy data from a spreadsheet, format a document, and hit send.

## 2. Choose a no‑code automation platform  
I evaluated three options and settled on **Zapier** because it offered the most built‑in apps for Google Workspace and a free tier that covered my initial volume. The other alternatives (Make, n8n) are excellent, but Zapier’s visual editor let me get a working flow in a single afternoon.

## 3. Build the workflow  
**Trigger:** A new row is added to a Google Sheet when a project status changes to “Ready for delivery.”  
**Action 1:** A Zapier “Formatter” step converts the sheet data into a Markdown template.  
**Action 2:** The formatted content is sent to **PDFMonkey**, which returns a PDF file.  
**Action 3:** A “Gmail” action attaches the PDF and sends it to the client’s address, using a pre‑written template that includes the project name and a brief note.

I set the Zap to run **once per day** to keep the number of executions low, which stays well within the free tier limits (up to 100 tasks per month). The entire chain processes about **30 projects each month**, translating to roughly **7.5 hours** of manual work saved.

## 4. Measure and iterate  
After the first month, I checked the time logged in my task tracker. Manual time dropped from an average of 4.5 hours per week to 1 hour, a **78 % reduction**. I also saw a modest increase in client satisfaction scores, which helped me secure two repeat contracts.

## 5. Scale or diversify  
With the basic flow stable, I duplicated the Zap for a different client segment that required a CSV export instead of a PDF. That secondary workflow adds another **5 hours** of saved time each month. The combined side hustle now generates roughly **$500** in extra revenue, based on the hourly rate I charge for the same tasks when done manually.

## Honest limitation  
The main trade‑off is the **initial time investment** to design, test, and maintain the automations. Setting up the first workflow took me about **12 hours** of trial and error, and any change in the source app’s API (for example, a Google Sheet column rename) can break the flow, requiring a few hours of re‑configuration each month. This upfront effort means the side hustle isn’t completely hands‑off, but the recurring time saved quickly outweighs the maintenance cost.
