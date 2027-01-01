# Zero-cost automation

## Zero‑Cost Automation

I build automation without spending money on software. The tools I use are free, and the workflows are simple enough to maintain without a budget.

### Choose a free trigger app  
I start with Gmail because it offers a built‑in “new email” trigger. I create a filter that watches for messages whose subject contains the word “Invoice”.

### Pick a free action app  
I connect the trigger to Trello, which lets me create a card automatically. The Trello free plan allows unlimited boards and cards, so there is no cost for the action.

### Connect the accounts  
Both Gmail and Trello are linked through OAuth. I grant the necessary permissions once, then the integration runs without further input.

### Define the task  
The Zap (Zapier free tier) is set to:  
- Trigger: “New email matching filter”.  
- Action: “Create card in Trello board ‘Invoices’ with title set to the email subject and description set to the email body”.  

I test the Zap with a sample email; the card appears in Trello within seconds.

### Keep the workflow lightweight  
I limit the Zap to a single trigger and a single action to stay within the 100‑task monthly cap of the free tier. Each execution takes less than a minute, so the quota fills slowly.

### Optional self‑hosted alternative  
If the task count becomes a concern, I can run n8n in a Docker container on a low‑cost VPS. The software itself is open source and costs nothing; the only expense is the server’s electricity and bandwidth, which I consider negligible.

### One honest limitation  
The free tier of the automation platform caps the number of tasks per month, so I must monitor usage and keep each workflow minimal. Exceeding the limit pauses new automations until the next cycle.

These steps let me automate routine tasks without any monetary outlay, and the approach works whether the article is read tomorrow or months from now.
