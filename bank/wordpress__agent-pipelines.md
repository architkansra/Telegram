# Agent pipelines

# Building Agent Pipelines for Automated Online Earning

I stopped manually chasing leads and started building agent pipelines instead. A pipeline is not one chatbot. It is a sequence of agents, each with a single job, passing structured data to the next step until a task completes or money moves. I run mine to handle prospecting, qualification, outreach, and delivery for a digital product funnel. Here is how I built it, what it costs, and where it breaks.

## The pipeline architecture

My pipeline has four agents. Each agent is a small script or automation block with a narrow instruction set and a defined output format. They do not chat with users. They process records.

**Agent 1: Intake.**  
This agent pulls new rows from a Google Sheet where I paste raw prospect data—usually website URLs and business names. It outputs a clean list with domain, contact form URL, and industry tag. I cap it at 200 records per run so I do not burn through API credits or trigger rate limits.

**Agent 2: Enrichment.**  
This agent visits each domain, looks for a contact page or email pattern, and validates the address against an email verification API. It throws out anything invalid. From 200 raw inputs, I typically keep about 110 verified contacts. It writes the result back to the sheet with a status column: `verified`, `invalid`, or `no_contact_found`.

**Agent 3: Outreach drafting.**  
This agent takes verified contacts and writes a first-contact message. It uses a template with three variables: business name, a specific observation from the website, and the product I am offering. It is instructed to keep messages under 60 words and to avoid hype language. The output lives in a draft column. I review a random sample of ten messages per batch before enabling sending.

**Agent 4: Delivery and logging.**  
This agent sends the drafted messages through an SMTP relay, waits three days, checks for a reply using IMAP, and logs the outcome. If there is a reply, it flags the row for manual follow-up. If there is no reply, it sends one automated follow-up after four days. It records sent, bounced, replied, and unsubscribed counts in a separate summary sheet.

## Numbers I track

I run the pipeline twice per week. Here is what a typical batch looks like:

- Raw inputs: 200 prospects  
- Verified contacts: 110  
- Messages sent: 105 (5 skipped due to missing data)  
- Replies received: 13  
- Sales calls booked: 3  
- Closed sales: 1  
- Product price: $89  
- Revenue per batch: $89  
- Tool costs per batch: roughly $4 in API and verification fees

That is not passive income in the sense of zero work. It is automated income with a maintenance tax. The pipeline runs while I sleep, but I still spend about 30 minutes per batch reviewing drafts and handling replies that the agent cannot resolve.

## Tools I actually use

I do not recommend buying a proprietary "agent platform." I glue together tools I already pay for:

- **n8n** or **Make** for orchestrating the sequence and scheduling runs  
- **Google Sheets** as the database and queue  
- **OpenAI API** or **Anthropic API** for message drafting  
- **Hunter.io** or **NeverBounce** for email verification  
- **Postmark** or **SendGrid** for SMTP delivery  
- **Stripe** for payment collection after a sale is closed

If you prefer code, you can replace the orchestration layer with a Python script using LangChain or CrewAI, but the logic stays the same:
