# AI agents

# I Use AI Agents to Run Parts of My Online Earning System

I built my first AI agent to handle lead follow-up while I was offline. It reads incoming messages from a contact form, checks them against a pricing sheet in Google Sheets, and drafts a reply in Gmail. I review and send. The whole thing runs on n8n, calls the OpenAI API, and costs roughly $0.08 per lead in API fees.

Here is the exact setup I use:

1. **Pick one narrow task.** Do not try to automate "my business." I started with lead qualification only. Later I added invoice reminders and product listing updates.
2. **Give the agent read/write access to exactly one tool.** My agent can read a Google Sheet and draft emails. It cannot send them without my click. This prevents a bad prompt from emailing my entire list at 3 a.m.
3. **Write a strict system prompt.** I tell the agent: "You are a sales assistant. Reply only if the lead mentions a budget over $500. Otherwise, tag them as low priority and do not draft a response." Specific constraints beat vague instructions.
4. **Run it on a schedule.** I use a cron trigger in n8n every six hours. The agent pulls new rows, processes them, and writes results back to the sheet.
5. **Sample the output weekly.** I open five random conversations the agent handled and check the tone. If it starts sounding pushy, I tighten the prompt.

Numbers from my setup: the agent processes about 40 inquiries per week. It replaced roughly two hours of manual data entry and drafting. My monthly API spend for this workflow is under $15.

The honest trade-off is fragility. If the contact form adds a new required field or Google Sheets changes a column name, the workflow breaks and I spend an hour fixing selectors instead of earning. Agents save time, but they trade it for maintenance work.
