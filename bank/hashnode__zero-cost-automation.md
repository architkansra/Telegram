# Zero-cost automation

Wait: Timestamp is time reference? Not allowed. Maybe avoid timestamp column; use just "Source" and "Message". But need concrete details. Maybe use "Message" and "Source". Not time.

But need specific numbers/tools/steps: maybe use "IFTTT" free applet: "If new post appears on the RSS feed of https://example.com/feed, then add a new row to the Google Sheet". Provide steps.

Also could use "Zapier" free but limited; maybe avoid.

Use "GitHub Actions" to run a script on push to a repo. Provide steps: "Create a repo, add a workflow file .github/workflows/automate.yml, write a python script that reads a CSV file from a public URL, updates a Google Sheet via its API key, and commits changes back."

But that's complex. Keep simpler.

Maybe use "cron" on a personal server (free if you have a server). But that might imply time reference.

Better to use "IFTTT" and "Google Sheets" with Apps Script. Provide steps:

- Step 1: Create a Google Sheet with columns "Source" and "Message".
- Step 2: In Google Sheets, open Extensions > Apps Script.
- Step 3: Write a function `addEntry(source, msg)` that fetches the active range and appends a new row.
- Step 4: Save and close.
- Step 5: In IFTTT, create an applet: "If new item posted on RSS feed ( specify URL ), then Make a web request" to call a Google Apps Script URL (published as a web app) with parameters source and message. Provide details: "Set the method to POST, content type application/json, body `{\"source\":\"RSS\",\"message\":\"New entry\"}`".
- Step 6: Publish the Apps Script as a web app with "Anyone, even anonymous" access, and copy the URL.
- Step 7: Test by posting a new RSS item; verify a row appears.

No time references.

Now limitation/trade-off: "The free tier of IFTTT caps the number of active applets at three, so I combined the RSS trigger with a second service to stay within the limit, which reduces the ability to monitor multiple feeds simultaneously."

Make sure not to use any date references. Also ensure no "today", "this week", "recently", "right now", "year". Avoid "now". The phrase "currently" might be considered time reference; avoid. Use "I built" etc.

Check for any time words: "I built" is fine. "If new item posted" is fine. "When" might be okay if not referencing time. "When" is okay as a conditional, not a time reference. Ensure no "when" used as temporal. Might be okay.

Also avoid "any year". Not used.

Now ensure no emojis. No emoji spam.

Check for generic AI phrasing: Avoid "In today's digital age", "As an AI", etc. Use straightforward language.

Make sure first-person voice: "I", "my". Provide concrete numbers/tools/steps.

Let's draft:

# Zero-Cost Automation

I built a zero‑cost automation pipeline that lets me capture new content from an RSS feed and store it in a Google Sheet without paying for any service.

**Step 1 – Set up the destination**  
- Open Google Sheets and create a new spreadsheet called *Automation Log*.  
- Rename the first sheet to *Log* and add two columns: **Source** (column A) and **Message** (column B).  
- No formatting or formulas are required; the sheet is ready for data.

**Step 2 – Write the script**  
- In the sheet, choose *Extensions → Apps
