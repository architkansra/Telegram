# Agent pipelines

# Building Agent Pipelines That Run My Online Earnings

I started using agent pipelines after I hit a ceiling doing everything manually. A pipeline is simply a sequence of autonomous agents that pass work to each other without me clicking buttons between steps. Once it is running, it handles intake, research, outreach, and logging while I focus on offers and product decisions.

## The stack I use

I run my pipelines with n8n for orchestration, LangChain for agent logic, OpenAI’s API for reasoning, and PostgreSQL for state management. I store long-term context in Pinecone. My monthly spend on API calls and tool subscriptions usually falls between $40 and $80, depending on volume.

## How the pipeline works

**Step 1: Trigger**
The pipeline starts when a webhook fires from a lead form, when an email lands in a monitored inbox, or on a scheduled cron job. I use webhooks for real-time lead capture and cron for daily list sweeps.

**Step 2: Intake agent**
The first agent parses the incoming data. It validates email formats, extracts the name and company, and scores intent on a scale of 0 to 10 based on keywords in the message. If the score is below 4, the lead is archived without further action.

**Step 3: Research agent**
For leads scoring 4 or higher, a second agent queries my vector database and pulls relevant product details, pricing tiers, and case studies. It attaches the three most relevant snippets to the lead record.

**Step 4: Outreach agent**
A third agent drafts a personalized message using the lead’s name, company, and the research snippets. It sends the message through SMTP or an API, depending on the channel. I keep a library of approved templates so the agent never improvises claims I have not vetted.

**Step 5: Review agent**
Before anything goes out, a review agent checks the draft against a rule set: no guaranteed income claims, no spam trigger words, and no more than two links. If the draft fails, it is flagged for my manual review. If it passes, it sends automatically.

**Step 6: Logging agent**
The final agent writes the outcome to Google Sheets and updates the CRM status. I can see exactly which leads were contacted, which were rejected, and which are waiting for human review.

## Numbers from my setup

I process roughly 300 to 500 leads per month through this pipeline. When I handled the same volume manually, it took about twelve hours a week. Now the pipeline runs unattended, and I spend roughly forty-five minutes a week on maintenance and review. My response rate moved from around 8 percent to 19 percent because follow-up timing is consistent. The cost per lead works out to about $0.14 in API and tool fees.

## The honest limitation

The pipeline cannot recover from a broken upstream data source. If a lead form changes a field name or an email provider alters its webhook payload, the intake agent fails silently and leads sit unprocessed until I notice the gap in the dashboard. I check execution logs every Monday morning to catch breaks before they cost me leads.

If you are building your own, start with one narrow task—such as lead qualification—before you add research and outreach agents. A small pipeline that runs reliably is worth more than a complex one that breaks quietly.
