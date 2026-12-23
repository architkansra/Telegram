# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I stopped trying to make one AI agent handle my entire online-earning funnel. My first attempt was a single prompt meant to capture leads, qualify them, write offers, and collect payments. It hallucinated pricing, forgot to follow up, and broke every time a prospect used an unusual email subject line. What actually worked was splitting the work into a pipeline of agents, each with one narrow job and a strict hand-off to the next.

An agent pipeline is a chain where the output of one agent becomes the input of the next. Instead of asking a model to "run my business," I give it a specific step: extract data, check criteria, match an offer, or send a message. Each agent runs behind an API call, and a workflow tool moves the data between them.

Here is the pipeline I use for inbound digital-product sales.

## The Pipeline I Run

**Step 1: Ingestion agent**  
A webhook catches new submissions from my website form and support inbox. The agent parses the raw text and pulls out name, email, stated budget, and goal. It outputs a structured JSON record.  
Tools: n8n webhook, Gmail API, OpenAI API for parsing.

**Step 2: Qualification agent**  
The JSON record goes to a second agent that checks three rules: budget over $500, located in the United States, and goal matches one of my three product categories. If any rule fails, the agent sends a polite decline and closes the ticket. If all pass, it flags the lead as qualified.  
Filter rate: about 60 percent of inbound leads do not qualify.

**Step 3: Offer-matching agent**  
Qualified leads move to a third agent that reads the goal field and selects the matching product from a pricing table stored in Airtable. It writes a short proposal, inserts the correct price, and generates a Stripe payment link.  
Product options: a $497 template pack, a $1,200 audit, and a $3,000 implementation package.

**Step 4: Delivery agent**  
The proposal and payment link are sent by email. The agent also logs the lead, product, and link in a Google Sheet so I have a single source of truth.  
Tools: SendGrid for email, Stripe API for payment links, Google Sheets API for logging.

**Step 5: Follow-up agent**  
If no payment is recorded within 48 hours, the agent sends one reminder.
