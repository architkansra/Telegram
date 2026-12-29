# Zero-cost automation

# Zero‑Cost Automation

## Overview  
I automate repetitive workflows without spending a cent. The approach relies on free services and simple scripts that trigger actions when specific conditions are met.

## Tools I Use  
- **Google Sheets** – stores data that can be watched for changes.  
- **IFTTT** – creates applets that react to new rows in a sheet and post to Slack, email, or other services.  
- **n8n** – self‑hosted workflow engine that runs on a cheap VPS (the software itself is free).  
- **GitHub Actions** – runs lightweight jobs on a schedule or webhook without cost for public repositories.  
- **Python** – used for custom scripts that read a CSV file and push updates to an API.

## Step‑by‑Step Setup  

### 1. Define the repetitive task  
I needed to move every new support ticket from a Google Form into a Trello board so the team could see it instantly. The manual step was copying the URL, opening Trello, and creating a card.

### 2. Choose a trigger  
In Google Sheets, I added a column called “Processed”. When a new row appears, the “Processed” cell is left blank. I set up an IFTTT applet that triggers when a new row is added with “Processed” empty.

### 3. Build the action  
The IFTTT applet calls a webhook URL that I defined in n8n. The webhook triggers a workflow that does the following:  

- Reads the ticket title and description from the sheet.  
- Uses the Trello API to create a card on a specific board.  
- Updates the “Processed” column to “Yes” so the same row will not fire again.

### 4. Test and verify  
I submitted a test entry through the Google Form. Within seconds, a new card appeared on Trello, and the “Processed” cell changed to “Yes”. The entire loop ran without any manual intervention.

### 5. Scale with GitHub Actions  
For nightly data clean‑up, I wrote a Python script that pulls a CSV from a public URL, removes duplicate rows, and pushes the cleaned file back to the same Google Sheet. I scheduled the script with GitHub Actions to run on a recurring basis. The free tier allows 2,000 minutes per month, which is more than enough for a 30‑minute job.

## Concrete Results  
- Manual card creation time dropped from an average of 4 minutes per ticket to under 30 seconds.  
- I process roughly 150 tickets per week with zero additional labor.  
- The free tier of IFTTT supports up to 3 active applets, which is sufficient for my current needs.

## Honest Limitation  
The free tier of IFTTT caps the number of active applets at three. When I wanted to add a second workflow (posting updates to a Discord channel), I had to combine actions into a single applet, which reduced flexibility and required extra steps in the workflow.

## Why It Works  
All components are free to use, and each can be configured without writing code. The combination of a spreadsheet trigger, a webhook, and an API call creates a reliable loop that runs continuously as long as the data source changes.

## Takeaway  
Zero‑cost automation is achievable by linking existing free tools together. The key is to identify a clear trigger, use a webhook or API to perform the action, and keep the workflow simple enough to stay within free limits. The main trade‑off is the restriction on the number of separate automations you can run simultaneously.
