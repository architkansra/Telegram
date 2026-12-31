# Freelancing with AI agents

# Freelancing with AI Agents

I have built a reliable freelance practice around AI agents, and the system works consistently whether I’m drafting proposals, handling revisions, or managing invoicing. Below is the exact workflow I follow, the tools I use, and the trade‑off I’ve learned to live with.

## Defining the Agent’s Role  
I create a single‑purpose agent that takes a client brief and outputs a structured proposal. The agent is built with **LangChain** (version 0.30) and calls the **OpenAI** API for language generation. The prompt template is concise:

```
You are a freelance consultant. Based on the following client brief, produce:
1. A headline that captures the main objective.
2. A three‑paragraph summary of the problem and proposed solution.
3. A bullet list of deliverables with estimated effort.
4. A total price in USD, assuming $55 per hour of work.
Use the data in the JSON payload.
```

## Data Preparation  
I store client briefs in a **CSV** file with three columns: `id`, `title`, `description`. Each row is processed by a short Python script (Python 3.11) that:

1. Reads the CSV line by line.
2. Parses the JSON payload for the agent.
3. Sends the request to the OpenAI endpoint using the `openai.ChatCompletion.create` call.
4. Writes the agent’s response to a new CSV column `proposal`.

The script runs on a **cron** schedule that fires every 15 minutes, ensuring fresh proposals are always available.

## Automation of Delivery  
After the proposal is generated, I use a **Zapier** workflow that:

1. Triggers when a new row appears in the `proposals` CSV.
2. Converts the markdown proposal to PDF with **pandoc**.
3. Sends the PDF via **Gmail** API to the client’s address, including a brief personalized note.

## Pricing and Time Tracking  
I charge **$55 per hour** for the work the agent performs plus **$15** of my own review time per proposal. On average, the agent’s output requires 45 minutes of processing and 15 minutes of my edits, resulting in a total effort of one hour per proposal. This translates to a **$70** price point per client, which I round to **$75** to cover platform fees and taxes.

## Tracking Income  
A simple **Google Sheets** spreadsheet receives data from the script via the Google Sheets API. Each completed proposal adds a row with:

- `id`
- `client_name`
- `proposal_date` (the date the script generated the proposal)
- `revenue` (the $75 amount)

I review the sheet weekly to reconcile payments and spot any discrepancies.

## The Honest Limitation  
The primary trade‑off is that the agent sometimes misinterprets ambiguous client language, producing proposals that are either overly technical or too generic. In those cases, I must spend additional time rewriting sections, which reduces the net hourly rate. I mitigate this by adding a short “clarification” step in the prompt, asking the agent to request missing details when confidence is low.

## Why This Works Long‑Term  
Because the system relies on stable, widely supported tools (LangChain, OpenAI, Python, Zapier, Gmail API, Google Sheets), it remains functional even as client demand fluctuates. The automation eliminates repetitive manual work, freeing me to focus on client acquisition and high‑value strategy rather than routine drafting.

By keeping the workflow simple, the numbers concrete, and the limitation transparent, I can offer a service that stays valuable regardless of when it is read.
