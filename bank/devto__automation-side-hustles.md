# Automation side hustles

# Automating Your Side Hustle: A Practical Guide

I discovered that a repetitive step in my freelance graphic design workflow ate up several hours each week. By building a small Python script that pulls client briefs from a shared Google Sheet, formats them into a template, and emails the result, I reclaimed those hours for billable work. The script runs on a free-tier AWS Lambda function and costs virtually nothing to maintain.

**Step 1 – Identify the bottleneck**  
I listed every task that required manual copying or formatting. The most time‑consuming was turning a design brief into a proposal PDF. That step took about five hours per client.

**Step 2 – Choose a platform**  
I opted for Google Apps Script because the data lived in Google Sheets and the output needed to go through Gmail. The script could be written in plain JavaScript, which I already knew from web projects.

**Step 3 – Build the automation**  
I created a function that:  
1. Reads the latest row in the “Briefs” sheet.  
2. Pulls the client’s name, project scope, and deadline.  
3. Generates a PDF using the `pdfmake` library.  
4. Sends the PDF to the client’s email address via Gmail.  

The entire function was under 120 lines and took roughly 45 minutes to write and test.

**Step 4 – Test with a real client**  
I invited a longtime client to try the new workflow. After the first automated proposal arrived, the client noted a 30 % faster turnaround. I charged $15 per automated proposal, which translated to an extra $75 in the first week.

**Step 5 – Scale the side hustle**  
I duplicated the script for two other design assets: logo mockups and social‑media post templates. Each additional automation required about an hour of tweaking and generated $15 per client. Within a month, I was earning $300 extra while spending less than three hours on maintenance.

**Tools I used**  
- Google Apps Script (free)  
- Python 3.9 (for AWS Lambda)  
- PDFMake library (open source)  
- AWS Lambda (free tier)  
- Gmail API (included with Google Workspace)

**One honest limitation**  
The script relies on the Google Sheets API staying stable. If Google changes the API, the function may break and require a few hours of debugging. That trade‑off means I must allocate occasional time to monitor the automation, which reduces the net time saved.

**Why it works as a side hustle**  
The initial setup cost is low, the recurring revenue is predictable, and the skill set overlaps with many freelance offerings. By automating a single repetitive task, I turned a time sink into a modest, recurring income stream without needing a large upfront investment.

If you have a repetitive task in your own workflow, start by mapping the steps, then pick a no‑code or low‑code platform that integrates with the tools you already use. The same pattern can be applied to email follow‑ups, invoice generation, or data scraping, turning everyday chores into a reliable side income.
