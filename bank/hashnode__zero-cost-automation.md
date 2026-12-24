# Zero-cost automation

# Building a Zero-Cost Automation Workflow: My Hands-On Experience with N8N and Make

I used to spend hours every week manually copying data from my email inbox to a spreadsheet, then tagging those entries in my project management tool. It was tedious, error-prone, and boring. Then I decided to build a simple automation that cost me exactly zero dollars in software fees. It wasn’t magic; it was just connecting a few free-tier tools together.

Here is exactly how I built it, the specific tools I used, and the one trade-off that still bites me sometimes.

## The Goal

I wanted an automation that would:
1. Watch a specific Gmail label for new emails.
2. Extract the subject line and sender email.
3. Create a new row in a Google Sheet.
4. Send a Slack notification to a specific channel.

## The Tools

I chose **n8n** as the core automation engine because its self-hosted version is free and open-source. I used **Gmail**, **Google Sheets**, and **Slack** because I already had accounts for them, and their free tiers were sufficient for my low-volume needs.

If you don’t want to host anything, **Make.com** (formerly Integromat) offers a generous free tier with 1,000 operations per month, which is enough for most small projects. I’ll focus on n8n here because it gives you full control without monthly limits on the number of workflows, provided you have a server.

## Step-by-Step Setup

### 1. Hosting n8n
I deployed n8n on a small Virtual Private Server (VPS) using Docker. If you don’t have a server, you can use **n8n Cloud**’s free trial, but for true zero-cost, self-hosting is the way. I used a $5/month DigitalOcean droplet, but since I already had one running, the marginal cost was zero.

To install:
```bash
docker run -it --rm --name n8n -p 5678:5678 n8nio/n8n
```
Then I accessed `http://your-server-ip:5678` and created an admin account.

### 2. Connecting Gmail
In n8n, I added a **Gmail** node. I used OAuth2 to connect my Google account. I set the operation to "Watch for new emails" and filtered by the label "Automation Test". This node polls Gmail every few minutes.

### 3. Processing Data
I added a **Code** node (JavaScript) to extract the sender’s email address and the subject line. This was necessary because the Gmail node returns raw email data, and I needed clean fields for the spreadsheet.

```javascript
// Extract sender and subject
const sender = $item().json.from[0].email;
const subject = $item().json.subject;

return {
  json: {
    sender: sender,
    subject: subject
  }
};
```

### 4. Writing to Google Sheets
I added a **Google Sheets** node. I connected my Google account and selected the "Append row" operation. I mapped the `sender` and `subject` fields from the previous step to the corresponding columns in my sheet.

### 5. Notifying Slack
Finally, I added a **Slack** node. I connected my Slack workspace and set the message to: `"New email from {{ $json.sender }}: {{ $json.subject }}"`. I sent it to my #automation-test channel.

## The One Honest Limitation

The biggest drawback of this zero-cost setup is **polling latency**. Because I’m using Gmail’s API to poll for new emails, there’s a delay. n8n’s free tier (or self-hosted) doesn’t support true webhooks for Gmail without additional configuration. This means my automation might take anywhere from 1 to 15 minutes to trigger after an email arrives. If you need real-time, sub-second responses, you’d need to pay for a higher-tier service or use a more complex webhook setup.

For my use case, this delay was acceptable. I didn’t need instant notifications; I just needed the data recorded.

## Why This Works

- **No Monthly Fees**: n8n is free if self-hosted. Gmail, Sheets, and Slack have free tiers.
- **Scalable**: I can add more nodes (e.g., send an email reply, update a CRM) without increasing costs.
- **Transparent**: I can see exactly what data is flowing through the system at any time.

## Final Thoughts

Building this automation took me about two hours. I didn’t need to be a developer; I just needed to understand how to connect nodes. The key is to start small. Don’t try to automate your entire business on day one. Start with one repetitive task, build the workflow, and then expand.

If you’re looking to save time without spending money, n8n is a powerful tool. Just be prepared to handle the minor delays inherent in polling-based systems.
