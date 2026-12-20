# Freelancing with AI agents

# I Outsource Parts of My Freelance Work to AI Agents

I used to spend Friday nights reconciling spreadsheets for clients who paid by the hour. An agent does that work while I sleep.

I run a solo freelance business writing technical documentation and managing small data pipelines. For two years, I did every repetitive task myself: drafting status emails, cleaning CSV exports, updating project boards, and summarizing meeting notes. My effective hourly rate kept dropping because I was billing for low-value administration.

I decided to delegate the predictable parts to AI agents. Not to replace client relationships, but to handle the execution layer.

## The stack I use

- **n8n** for workflow orchestration
- **OpenAI API** (GPT-4o) for reasoning and drafting
- **Google Sheets** as the task queue and database
- **Gmail** and **Slack** for client communication
- **Notion** as the project knowledge base

Monthly API cost runs about $60. The setup took one weekend.

## How the agent workflow works

**Step 1: Define the repeatable trigger.**  
I only automate tasks that happen on a schedule or arrive in a fixed format. Examples: a client uploads a raw data file to a shared folder, or a new row appears in my tracking sheet.

**Step 2: Build the agent loop.**  
In n8n, I create a workflow that:
1. Watches for a new row in a Google Sheet labeled "To Process."
2. Sends the row contents to the OpenAI API with a system prompt that defines the output format.
3. Parses the JSON response.
4. Writes the result back to a second sheet labeled "Review Queue."

**Step 3: Add a human checkpoint.**  
The agent never sends anything directly to a client. It drafts the email or document, then drops a link into a Slack channel I monitor. I click "approve" or edit the draft before it goes out. This catches hallucinations and tone mismatches.

**Step 4: Close the loop.**  
Once I approve, the workflow sends the email via Gmail, updates the status in Notion, and archives the source row.

## Concrete results

Before automation, I spent roughly 12 hours per week on status updates, invoice drafting, and data cleaning. After deploying three agent workflows, that dropped to about 2 hours per week. I now take on one additional retainer client without increasing my working hours.

One workflow handles weekly client reports. It pulls billing data from my time-tracking tool, summarizes completed tasks from Notion, and drafts a plain-language update. Accuracy is around 89 percent. The remaining 11 percent usually needs a name correction or a clarification about scope, which I catch during the human review step.

## The honest limitation

Agents cannot read the room. They do not notice when a client is hesitant about a deadline, and they cannot negotiate a scope change during a phone call. I still handle all sales calls, kickoff meetings, and difficult conversations myself. The agents execute; I maintain the relationship.

If you are considering this, start with one boring task that follows the same steps every time. Do not try to automate client strategy or creative direction. Automate the paperwork, keep the approval button, and reclaim the hours you used to spend on Friday nights.
