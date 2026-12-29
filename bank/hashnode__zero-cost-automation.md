# Zero-cost automation

# Building Zero-Cost Automation Pipelines

I stopped paying for automation tools after my monthly bill reached $89 for three simple workflows. The workflows were not complex: move form submissions to a spreadsheet, send a Slack alert, and archive email attachments. I rebuilt the same system using only free tiers and self-hosted open-source tools. It has run without a subscription cost for over two years.

## The zero-cost stack

I rely on five tools. None require a credit card to start, and none charge for the volume I process.

- **Google Apps Script**: Free with any Google account. Runs JavaScript in Google’s cloud. I use it for scheduled triggers and Gmail manipulation.
- **Make.com**: Free tier includes 1,000 operations per month. One operation equals one module execution in a scenario.
- **n8n**: Self-hosted via Docker. The community version is free. I run it on an old laptop with 4 GB of RAM and a 64 GB SSD.
- **GitHub Actions**: Free for public repositories with 2,000 minutes per month. Private repositories get a smaller allotment, but it is still sufficient for lightweight scheduled jobs.
- **Discord webhooks**: Free. I use them as a notification destination instead of paying for SMS or premium alerting services.

## A concrete pipeline: form submission to spreadsheet and alert

Here is the exact setup I use for a client intake form. It costs nothing per month and handles roughly 300 submissions.

### Step 1: Collect the data
I built the form with Google Forms. It is free, accepts unlimited responses, and deposits answers into a linked Google Sheet automatically. This removes the need for a separate database.

### Step 2: Watch for new responses
In Make, I created a scenario with the "Google Forms: Watch Responses" module. I set the polling interval to 15 minutes. Each new response consumes one operation. At 300 submissions per month, I use 300 of my 1,000 free operations.

### Step 3: Log and enrich
The next module appends a row to a Google Sheet. I map the timestamp, name, email, and project budget columns directly from the form response. I added a filter so the scenario only continues if the budget field is not empty. Invalid submissions stop here and do not consume further operations.

### Step 4: Notify the team
I added a Discord webhook module. Make sends a message to a private channel with the lead’s name and email. The webhook URL is free and takes two minutes to create in Discord server settings.

### Step 5: Send confirmation
The final module sends an email through Gmail. I use a simple template that thanks the submitter and lists the next steps. Because this runs through Make’s Gmail module, it counts as one operation per email.

Total monthly operations: approximately 900 to 1,200 depending on spam volume. I stay inside the free tier by filtering out incomplete submissions early.

## Self-hosted alternative for unlimited volume

When I needed more than 1,000 operations per month, I moved the logic to n8n running on my old laptop. I installed Docker, pulled the n8n image, and exposed port 5678 through my router. The laptop idles at roughly 15 watts. The only cost is electricity, which is less than $3 per month where I live.

In n8n, I built the same workflow: a "Google Sheets" trigger node watches for new rows, an "IF" node checks the budget field, a "Discord" node posts the alert, and a "Send Email" node confirms receipt. Because it runs on my hardware, there is no operation limit. The trade-off is that if
