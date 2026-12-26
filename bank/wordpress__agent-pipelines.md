# Agent pipelines

# Building Agent Pipelines for Automated Online Income

I run three automated income streams that route leads through a chain of AI agents before a human ever sees them. Each stream follows the same logic: capture, qualify, nurture, convert. I call this chain an agent pipeline, and it is the difference between manually chasing prospects and letting a system collect payments while I focus on product improvements.

## What an Agent Pipeline Actually Is

An agent pipeline is a sequence of autonomous or semi-autonomous steps that handle a specific business task without manual intervention at every stage. Think of it like an assembly line where each station is an AI agent with a defined job: one scrapes lead data, another enriches it, a third drafts outreach, and a fourth logs the result in a spreadsheet or CRM.

## My Pipeline Stack

I use Make.com as the orchestrator because it connects apps without custom code for most steps. For language tasks, I call the OpenAI API directly from Make using HTTP modules. I store lead records in Airtable, process payments through Stripe, and host the landing pages on WordPress. When I need custom logic, I write short Python scripts in Replit and trigger them via webhook.

## The Four-Stage Pipeline I Use

**Stage 1: Capture**
A WordPress form submits lead data to Make.com via webhook. The pipeline creates a record in Airtable with status "New."

**Stage 2: Qualify**
An AI agent reads the lead's form answers and company website. It scores the lead from 0 to 100 based on budget signals, industry fit, and urgency. Anything below 60 gets archived. Above 60 moves forward.

**Stage 3: Nurture**
A second agent drafts a personalized email sequence. It pulls the lead's name, pain point, and industry from Airtable, then writes three follow-up messages spaced four days apart. Make.com sends them through an SMTP relay. If the lead replies, the pipeline pauses automatically.

**Stage 4: Convert**
When a lead clicks the pricing link in an email, a third agent generates a Stripe payment link with a custom line item based on the service tier they viewed. The link goes out in the next email. Once Stripe records a successful payment, Airtable updates the status to "Paid" and a Slack notification hits my channel.

## Real Numbers From My Setup

Across my three pipelines, I process roughly 120 leads per month. The qualification agent filters out about 45 percent before any human spends time on them. Of the leads that reach the nurture stage, roughly 18 percent book a call, and about 30 percent of those calls convert to paid projects. The entire system runs on roughly $90 per month in tool subscriptions, not including my time.

## The Honest Trade-Off

The biggest limitation is edge-case handling. AI agents are confident even when they are wrong. I have seen a qualification agent mark a high-value lead as low-fit because the company website used unusual phrasing, and I have seen a nurture agent send an email that referenced a pain point the lead never mentioned. I review a random sample of ten leads per week to catch these errors, which means the pipeline is not fully hands-off. If you need perfect accuracy on every single interaction, a human must remain in the loop, which reduces the automation benefit.

## How to Start Without Breaking Anything

Do not build all four stages at once. Start with capture and qualify only. Connect your WordPress form to Make.com, send the data to Airtable, and use one AI agent to score incoming leads. Once that runs cleanly for thirty days, add the nurture stage. Add payment automation last. This sequence prevents a broken email sequence from damaging your reputation before you have fixed the lead intake logic.

Agent pipelines work
