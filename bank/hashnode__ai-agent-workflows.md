# AI agent workflows

# Building AI Agent Workflows for Automated Online Earnings

I stopped manually sending outreach emails after I built an agent workflow that handles research, drafting, and follow-ups without me touching the inbox. The system runs on a schedule I set once, and it has generated the majority of my freelance inbound leads for the past year. Here is exactly how it is put together, what it costs, and where it still breaks.

## What an agent workflow means here

An agent workflow is not a single chatbot. It is a chain of small, specialized programs that pass work to each other. One agent finds a prospect. A second agent writes a personalized message. A third agent checks the message for spam triggers before it sends. A fourth agent logs the result and schedules a follow-up if there is no reply.

Each agent has one job. They do not try to be general-purpose. That separation is what makes the system stable enough to leave running unattended.

## The stack I actually use

I keep the tool count low so I am not managing ten different subscriptions. My current setup runs on:

- **n8n** for workflow orchestration and scheduling
- **OpenAI API** (GPT-4o) for reasoning and writing
- **Supabase** for memory and lead storage
- **Resend** for email delivery
- **Serper.dev** for lightweight web research
- **Airtable** as the human-readable dashboard where I review outputs

Monthly tool cost: roughly **$89**. That excludes API usage, which averages **$40–$60** per month at my volume.

## The workflow, step by step

Here is the exact sequence that runs every weekday morning.

**Step 1: Trigger**
A new row appears in an Airtable base labeled "Outreach Queue." The row contains a name, company domain, and a short note about why they are a fit. n8n watches for new rows and pulls the record.

**Step 2: Research agent**
The first agent takes the company domain, queries Serper.dev for recent public information (hiring pages, press releases, founder interviews), and extracts three specific facts: what they sell, who the decision maker is, and one recent change or milestone. It writes those facts to Supabase.

**Step 3: Drafting agent**
A second agent pulls the research facts and writes a 90-word cold email. The instruction set forbids generic openers like "I hope you are doing well." It must reference one specific fact from Step 2 and end with a single, low-friction question. It outputs three subject line options and one body draft.

**Step 4: Review agent**
A third agent checks the draft against a blocklist of spam phrases ("guaranteed," "act now," "free money") and verifies the tone is not overly salesy. If it fails, the draft is rewritten automatically once. If it fails twice, the row is flagged in Airtable for my manual review.

**Step 5: Send agent**
If the draft passes review, n8n sends it through Resend using a verified domain. The message is sent from my actual inbox address, not a generic noreply domain, because deliverability depends on sender reputation.

**Step 6: Memory and follow-up agent**
The final agent logs the sent timestamp in Supabase and creates a follow-up task four days later if no reply is detected. It checks the inbox for replies using IMAP. If a reply arrives, the lead is moved to a "Human Reply" view in Airtable and the automation stops for that contact.

## Concrete results

Over a six-month period, this workflow sent approximately **1,200 outreach emails**. The reply rate was **3.4 percent**, which is modest but consistent. Two of those replies became retainer clients worth **$2
