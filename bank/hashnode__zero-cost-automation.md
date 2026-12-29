# Zero-cost automation

# Building a Zero-Cost Automation Engine: My Hands-On Guide to Free Tools

I used to spend hours every week manually copying data from email attachments into spreadsheets, then emailing those spreadsheets to three different team members. It was tedious, error-prone, and completely unnecessary. Today, I run a fully automated workflow that handles that exact task without me touching a keyboard, and I built it using only free tools.

The secret isn’t finding a cheap subscription; it’s combining free-tier APIs and open-source logic in a way that feels like magic until you see the code. Here is exactly how I built a zero-cost automation system that saves me about five hours a week.

### The Core Philosophy: Free Tiers Are Enough

Most automation platforms (like Zapier or Make) charge you per task. If you run 1,000 tasks a month, you pay. But if you keep your volume under their free limits, you pay nothing. The trick is to use tools that have generous free tiers or are completely open-source.

I focused on three pillars:
1. **Trigger:** A free email parser.
2. **Logic:** A free code environment.
3. **Action:** A free spreadsheet API.

### Step 1: The Trigger – Gmail + App Script

I didn’t use a third-party trigger service. I used Google Apps Script, which is free and built into Gmail.

Here’s the concrete step:
- I created a filter in Gmail for emails with a specific label (e.g., "Invoice").
- I wrote a simple Apps Script that triggers when a new email arrives with that label.
- The script extracts the attachment (PDF or CSV) and parses the data.

**Why this works:** Google gives you 5 minutes of execution time per script run, which is plenty for parsing a single email. No external service needed.

### Step 2: The Logic – Python in Google Colab

For more complex data transformation, I moved the logic to Google Colab. It’s a free Jupyter notebook environment that runs Python in the cloud.

I wrote a Python script that:
- Reads the extracted data.
- Cleans it (removes headers, fixes date formats).
- Calculates totals.

**The limitation:** Colab has a runtime limit of 12 hours continuous use, but since my script runs for seconds, this is irrelevant. The real limitation is that you need to manually re-run the script if you want to process historical data, but for live automation, it’s perfect.

### Step 3: The Action – Google Sheets API

I used the Google Sheets API to write the cleaned data into a master spreadsheet. The API is free for up to 60 requests per minute, which is more than enough for my workflow.

I created a service account in Google Cloud Console (free) and generated a JSON key. I then used the `gspread` library in Python to authenticate and write data to the sheet.

### The Complete Workflow

1. **Email arrives** with "Invoice" label.
2. **Apps Script** triggers, extracts attachment, and sends data to a webhook.
3. **Colab** receives the webhook, runs the Python script, and cleans the data.
4. **Google Sheets API** writes the cleaned data to the master sheet.
5. **Email notification** sent to the team via Gmail API (free).

### One Honest Trade-Off

The biggest trade-off is **maintenance**. Because you’re stitching together free tools, you’re responsible for keeping the connections alive. If Google changes its API structure, your script breaks. You need to be comfortable reading documentation and debugging code. If you’re not a coder, this might feel overwhelming at first. But once you build it, it’s robust.

### Tools I Used

- **Google Apps Script:** Free, built-in.
- **Google Colab:** Free, cloud-based Python.
- **Google Sheets API:** Free, up to 60 requests/minute.
- **Gmail API:** Free, for sending notifications.

### Why This Beats Paid Tools

Paid tools like Zapier are easier to set up, but they charge per task. If you automate 10,000 tasks a month, you’ll pay $20–$50. With my zero-cost stack, I pay $0. The only cost is my time to build it once.

### Final Thoughts

Zero-cost automation isn’t about finding a hidden discount code. It’s about leveraging the free tiers of powerful tools and connecting them with simple code. I’ve been running this system for over a year, and it hasn’t missed a beat. If you’re willing to spend a few hours learning the basics of APIs and scripting, you can build a automation engine that rivals paid services for free.

Start small. Pick one repetitive task. Build the trigger. Add the logic. Connect the action. You’ll be surprised how much time you reclaim.
