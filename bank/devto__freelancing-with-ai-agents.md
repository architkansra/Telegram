# Freelancing with AI agents

# Freelancing with AI Agents: My Setup and What Actually Works

I use three AI agents to run the backend of my freelance business. One handles research, one drafts proposals, and one tracks follow-ups. They do not replace my client work, but they handle the administrative drag that used to eat my mornings.

Here is the exact setup I run, the numbers I track, and the one trade-off I accept.

## The stack I use

I keep the tool list short so I am not debugging integrations instead of billing clients.

- **Orchestration:** n8n (self-hosted on a small VPS). It connects the agents to my email, calendar, and database without writing custom glue code for every step.
- **Reasoning:** OpenAI Assistant API and Anthropic Claude, depending on the task. I use Claude for long-form drafting and OpenAI for structured data extraction.
- **Research:** Perplexity API and SerpAPI for web lookups.
- **Memory:** Airtable. Every lead, proposal, and client note lives in a base that the agents can read and write to.
- **Notifications:** Gmail and Slack. Agents draft messages there; I hit send.

Total monthly spend on API tokens and hosting stays under $60. That is cheaper than one hour of my billable time.

## Agent one: Research and lead qualification

Before I had an agent, I spent roughly 45 minutes researching every inbound lead. I would visit their website, read their About page, check their tech stack, and decide if they were a good fit.

Now the workflow looks like this:

1. A lead submits my contact form.
2. n8n captures the submission and sends the website URL to the research agent.
3. The agent scrapes the homepage, pulls the company description, identifies the industry, and estimates company size from public data.
4. It writes a one-paragraph summary and a fit score from one to ten.
5. The result lands in Airtable and pings me in Slack.

The agent finishes in about three minutes. I review the score and decide whether to reply. I have stopped chasing low-fit leads entirely because the agent surfaces them before I waste time on a discovery call.

## Agent two: Proposal drafting

I used to write every proposal from scratch. Even with templates, I spent two hours customizing scope, timeline, and pricing for each client.

The drafting agent works like this:

1. I fill out a short intake form with the client's goals, budget range, and deliverables.
2. The agent queries my Airtable base for three relevant past projects.
3. It writes a first draft covering problem statement, proposed approach, timeline, and investment.
4. It saves the draft as a Google Doc and notifies me.

I edit the draft, adjust the numbers, and send it. My average proposal time dropped from two hours to twenty minutes. Because the agent pulls from real past work, the examples are accurate and specific, not generic filler.

## Agent three: Follow-ups and admin

The biggest leak in my freelance business was not bad work. It was forgotten follow-ups. I would send a proposal and then nothing for three weeks.

The admin agent watches my Gmail for threads where I sent a proposal but received no reply. After seven days, it drafts a short follow-up message and saves it as a Gmail draft. It also creates a calendar reminder for me to check in.

I still write the final message myself most of the time, but the agent ensures nothing slips through the cracks. My proposal response rate improved because follow-ups actually happen now instead of being postponed until I remember.

## Quality control: human in the loop

I never let an agent send a message to a client without my review. The rule is simple: agent drafts, human sends.

I read every proposal, every
