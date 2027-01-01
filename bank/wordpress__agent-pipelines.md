# Agent pipelines

# Building Agent Pipelines for Automated Online Earnings

I stopped building one-off AI prompts and started chaining them together. The difference is that a single prompt gives you one result, while an agent pipeline gives you a repeatable production line. In my setup, each agent handles one narrow job, passes structured data to the next agent, and never sees the full picture. That compartmentalization is what makes the system stable enough to run without daily supervision.

## What an agent pipeline looks like in practice

An agent pipeline is a sequence of autonomous steps where the output of one agent becomes the input of the next. I use this for niche-site outreach and affiliate offer placement. The pipeline starts with a trigger—usually a new entry in a spreadsheet or a fresh item in a feed—and ends with a published message, a drafted email, or a logged task.

Here is the four-agent chain I run:

**Agent 1: Intake.**  
Reads a target URL or RSS item. Extracts the site name, niche category, contact email, and a one-sentence summary. Outputs a JSON object. If the email field is empty, the pipeline stops and flags the row for manual review.

**Agent 2: Qualification.**  
Scores the prospect from 0 to 100 based on rules I hard-coded: domain age, presence of a monetization page, content freshness, and topic fit. Anything below 70 is rejected. Qualified leads move forward; rejected leads are archived with a reason code.

**Agent 3: Message drafting.**  
Receives the qualified JSON and writes a short outreach message. It pulls three variables: the prospect’s first name (if available), their niche, and one specific observation from Agent 1’s summary. The output is plain text under 120 words, no placeholders left blank.

**Agent 4: Delivery.**  
Sends the message through an email API or appends it to a queue in Airtable for manual approval. It logs the timestamp, the agent version used, and whether the send succeeded.

I orchestrate this with n8n, but Make or a custom Python script works the same way. The language models I use are split by task: a fast, inexpensive model for classification in Agent 2, and a stronger model for writing in Agent 3.

## The numbers I track

- **Cost per full pipeline run:** under $0.05 in API fees.
- **Volume:** roughly 100 prospects per day without manual intervention.
- **Pass rate:** about 30 percent make it from Agent 1 to Agent 4.
- **Reply rate:** between 2 and 5 percent, depending on the niche.

Those figures are not promises. They are what I see when the prompts are stable and the data sources are clean.

## Error handling and human checkpoints

Pipelines break when an agent hallucinates a missing field or returns malformed JSON. I handle this with two rules:

1. **Schema validation between agents.** If Agent 2 does not return a score between 0 and 100, the pipeline halts and sends me an alert instead of passing garbage to Agent 3.
2. **Human-in-the-middle for high-value targets.** If a prospect meets a revenue threshold I set, Agent 4 does not send automatically. It drafts the message and waits for my approval.

I review the logs once a week to catch drift. Prompts that worked last month can silently degrade when the underlying model changes, so I treat the pipeline instructions as code that needs version control.

## The honest limitation

The biggest trade-off is observability. When a single prompt fails, you know exactly why. When a four-agent pipeline fails, the error can live in any one of the steps, and the symptom often shows up two agents downstream. Debugging
