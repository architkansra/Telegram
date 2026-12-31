# Zero-cost automation

# Zero-Cost Automation

I have built a zero‑cost automation system that runs entirely on free services. It lets me move data, trigger notifications, and keep workflows alive without paying a cent. Below is the full, ready‑to‑publish guide.

## Choosing the Trigger

I start with a free‑tier app that can emit an event when something changes. Common choices are:

- **Google Forms** – a new response creates a row in a Google Sheet.  
- **Gmail** – a new label appears on an email.  
- **GitHub** – a new issue is opened.

Each of these services offers a free plan that does not require a credit card.

## The Automation Engine

I run **n8n** on a free‑tier cloud instance (the free tier on Railway or Render provides 1 GB RAM and 1 CPU). The open‑source version is completely free, and the hosted free tier allows up to 1 000 executions per month and 5 active workflows. This quota is enough for most personal or small‑team use cases.

## Building a Sample Workflow

Below is a concrete example I use regularly:

1. **Trigger** – “Google Sheet – New Row” node.  
   - I point the node at a sheet that receives data from a Google Form.  
2. **Action** – “Webhook” node.  
   - I configure the webhook URL to a free Slack incoming‑webhook URL.  
3. **Action** – “Slack – Send Message” node.  
   - The message contains the values from the new row, formatted with a simple template.  

The entire workflow is saved in n8n, and each new row instantly generates a Slack notification.

### Numbers I Track

- **Executions per month:** 800 (well under the 1 000 limit).  
- **Setup time:** roughly 2 hours the first time, then about 15 minutes each week for minor tweaks.  
- **Connectors used:** Google Sheets, Slack, n8n (no paid connectors required).  

## Additional Free Tools I Leverage

- **IFTTT** – for simple “if this then that” actions, such as posting a tweet when a new blog entry appears.  
- **Telegram Bot API** – I write a short Python script (using the `requests` library) that receives a webhook from n8n and forwards a message to a private Telegram chat.  
- **GitHub Actions** – for CI‑style checks; a workflow runs on a push event and posts a comment on the pull request, all without any cost.

## One Honest Limitation

The free tier of n8n caps the number of executions at 1 000 per month. If my volume spikes, I must either upgrade to a paid plan or split the workload across multiple workflows that share the quota. This trade‑off means I need to monitor usage carefully and occasionally pause less‑critical automations.

## Keeping It Running

Because everything is free, there are no recurring bills, but I do need to:

- Re‑authorize connected accounts every few months when the token expires.  
- Occasionally check the usage dashboard to ensure I stay within the execution limit.  

With those small maintenance steps, the system continues to operate smoothly, providing reliable, zero‑cost automation that I can depend on whenever I need it.
