# Freelancing with AI agents

# How I Freelance Using AI Agents

The first client I billed for agent work paid me $600 to build a lead-qualification workflow. It read incoming form submissions, searched the company website, and wrote a short summary with a recommended next step. I spent about six hours on it, and the client still uses it months later.

That project changed how I price freelance work. Instead of selling hours, I sell outcomes handled by an agent I configure once and maintain occasionally.

## What I mean by an agent

I do not mean a chatbot that greets visitors on a website. I mean a workflow that takes an input, reasons through steps, calls external tools, and delivers a result without me clicking buttons in between.

A typical agent I build follows this pattern:

1. Trigger: webhook, email, or scheduled check
2. Reasoning: an LLM decides what to do next
3. Action: search, database write, API call, or document generation
4. Review: a human approves or the result goes straight to the client
5. Output: Slack message, email draft, CRM entry, or PDF

## My stack

I keep the toolbox small so I do not spend more time maintaining infrastructure than building for clients.

- **n8n**: workflow orchestration, self-hosted on a $6 per month VPS
- **OpenAI API**: GPT-4o-mini for cheap classification, GPT-4o for complex reasoning
- **Serper.dev**: web search inside agent steps
- **Supabase**: memory and state storage between runs
- **Typeform or Google Forms**: intake triggers
- **Slack or Gmail**: delivery channels

Total monthly infrastructure cost for my own setup is under $30. Client-specific API usage is billed separately or baked into the monthly retainer.

## A concrete example

A marketing consultant receives about 60 inbound inquiries per month. A virtual assistant was spending five hours weekly copying details into a spreadsheet, checking the prospect’s website, and drafting a first email.

I built an agent that:

1. Watches the form submission webhook
2. Extracts name, company, and budget range
3. Searches the company domain via Serper.dev
4. Writes a personalized outreach draft based on what it finds
5. Posts the draft to a Slack channel for human approval
6. Logs the lead and outcome to Supabase

The client paid $1,200 upfront for the build and $300 per month for maintenance and prompt tuning. My build time was roughly 18 hours over two weeks. The effective build rate was about $66 per hour, plus recurring revenue that requires only an hour or two of attention each month.

## Steps to get started

1. **Pick one repetitive task** with clear inputs and outputs. Lead qualification, invoice parsing, and content summarization are good starting points.
2. **Map it as a flowchart**: trigger, think, act, review, output. Write down where a human must approve and where the agent can act alone.
3. **Build the reasoning step first**. Use a single prompt saved in a version-controlled text file. Test it with 10 real examples before connecting any tools.
4. **Add one tool at a time**. Search, then database, then email. Do not wire everything together on day one.
5. **Set a hard cost ceiling**. I tell clients that agent runs cost roughly $0.02 to $0.15 per execution in API fees, depending on volume and model choice. That prevents surprise bills.

## Pricing and packaging

I offer three packages:

- **Starter build**: $800–$1,500 for a single-agent workflow with one trigger and one output channel.
- **Multi-step
