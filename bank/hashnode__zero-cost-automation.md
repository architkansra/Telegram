# Zero-cost automation

# Zero‑Cost Automation  

I built a zero‑cost workflow that moves new content from an RSS feed to a Google Sheet and triggers an email alert. The entire stack runs on free services, requires only a few minutes to configure, and can be replicated with any feed you choose.

**Step 1 – Set up the trigger**  
- I opened an IFTTT account (free tier).  
- Created an applet: **Trigger** = “New feed item” from the RSS channel I selected.  
- **Action** = “Webhooks” → “Make a request”.  
- I set the **polling interval** to 15 minutes, which is the smallest interval allowed on the free plan.  

**Step 2 – Create the receiver**  
- In Google Cloud Console I deployed a tiny Apps Script project (free quota).  
- The script contains a `doPost(e)` function that parses the incoming JSON, extracts the title and link, and appends a new row to a Google Sheet using the `SpreadsheetApp` service.  
- The script runs within the free Apps Script quota (up to 90 seconds execution time per request).  

**Step 3 – Add the email notification**  
- I added a second applet in IFTTT: **Trigger** = “New row added to Google Sheet”.  
- **Action** = “Gmail” → “Send me an email”.  
- The email body includes the title, link, and a short excerpt extracted by the script.  

**Step 4 – Optional: generate a document**  
- I enabled the Google Docs API in the same project.  
- The script uses the `DocumentApp` service to create a new doc for each row, inserting the title as the heading and the link as a clickable URL.  

**Concrete numbers and tools**  
- **IFTTT**: 3 active applets, free plan, 15‑minute polling interval.  
- **Google Apps Script**: 1 project, 90 seconds max execution per request, free tier.  
- **Google Sheet**: unlimited rows within the free storage limit (15 GB).  
- **Google Docs API**: free quota of 100 documents per day (more than enough for typical personal use).  

**One honest limitation**  
The free IFTTT plan caps the number of applets at three and enforces a 15‑minute minimum polling interval. This means I cannot achieve sub‑15‑minute updates, and I must share the limited applet slots with other automations I may add later. The trade‑off is reduced timeliness for the sake of a completely zero‑cost solution.  

Overall, the workflow costs nothing beyond the time spent configuring the services, and it scales as long as the free quotas are not exceeded. It provides a reliable, repeatable process that works whether the article is read tomorrow or months from now.
