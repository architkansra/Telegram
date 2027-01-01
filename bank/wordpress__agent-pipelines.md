# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I remember the first pipeline I built cost me $47 in API calls and returned zero dollars. That was the moment I stopped treating agents like chatbots and started treating them like assembly lines.

An agent pipeline is a sequence of autonomous steps where each agent receives structured input, does one specific job, and passes structured output to the next agent. The chain does not branch into open-ended conversation. It moves data through stations until a result is produced—or rejected.

Here is the pipeline I run for automated lead-to-offer delivery, the tools I use, and the numbers behind it.

## The stack

I orchestrate everything in n8n. Reasoning happens through the OpenAI API. Lead data lives in Airtable. Payments process through Stripe. Outbound messages go through Twilio for SMS and SendGrid for email. Vector memory is stored in Pinecone so the pipeline can recall past interactions with the same lead without rebuilding context from scratch.

Each tool handles one responsibility. The agents never log into dashboards or click buttons. They exchange JSON.

## The pipeline steps

**Step 1: Intake agent.**  
A webhook captures a lead submission from a landing page. The agent parses the name, email, budget, and problem description. It assigns a score from 0 to 100 based on keyword matches and form completeness. Leads below 60 are logged and discarded. This costs roughly $0.04 per submission.

**Step 2: Qualification agent.**  
Qualified leads move to a second agent that checks the lead against an ideal customer profile stored in Airtable. It verifies industry, company size, and whether the lead already exists in the CRM. Duplicates are merged. New profiles are created with a status of "pending." This step takes about three seconds.

**Step 3: Offer agent.**  
Approved leads enter the offer agent. It pulls the lead's problem statement and matches it to one of five service templates in my knowledge base. It generates a personalized offer, including a price and a 48-hour validity window, then saves the draft as a record in Airtable. I review every draft before it goes out. This manual checkpoint costs me about ten minutes per day but prevents embarrassing mismatches.

**Step 4: Delivery agent.**  
Once I approve the draft, the delivery agent sends the offer via email and SMS. It logs the send time and message ID. If the lead does not respond within 24 hours, a follow-up agent triggers a second message with a shorter deadline.

**Step 5: Reconciliation agent.**  
A Stripe webhook watches for payment events. When a payment arrives, the reconciliation agent tags the lead as "paid" in Airtable and triggers an onboarding sequence. If payment fails, the lead returns to the offer agent with a revised discount of 10 percent, but only once. Repeat failures kill the lead automatically.

## The numbers

I process roughly 120 leads per month through this pipeline. The average API cost per lead is about $0.82. Roughly 6.4 percent of leads convert to a paid offer. The time from initial submission to delivered offer is under 90 seconds. Gross revenue attributable to this pipeline sits around $3,200 per month, after subtracting API and tooling costs but before taxes.

## The honest limitation

The trade-off is fragility. A prompt that parses budgets correctly in one month can fail when a lead writes "$5k" instead of "5000," or when an underlying model changes how it formats JSON. I spend about two hours every month fixing edge cases and rewriting prompts. If you cannot tolerate occasional broken handoffs and manual patching, an agent pipeline will cost more time than it saves.

##
