# Freelancing with AI agents

# Freelancing with AI Agents: How I Automate Client Work Without Replacing Myself

I run a small freelance practice doing technical writing and light software integration. For a long time, my bottleneck was the same as most freelancers: I spent too much time on the work around the work. Proposal research, first drafts, boilerplate code, status updates, and invoice follow-ups ate up hours that I could not bill.

I changed that by bringing AI agents into my workflow. Not as a replacement for my judgment, but as a junior team member that never sleeps and does not complain about repetitive tasks.

Here is how I actually use them, what I charge, and where the system breaks down.

## What I mean by an agent

When I say "agent," I do not mean a chat window where I paste a prompt and hope for the best. I mean a scripted sequence that can:

1. Take an input (a client brief, a GitHub repo URL, a spreadsheet of leads).
2. Call an LLM API to reason about that input.
3. Take action outside the chat window (write a file, post a comment, update a CRM record, send an email).
4. Stop and ask me for approval before doing anything irreversible.

I build these with Python scripts, headless browser automation, and webhooks. The LLM provides the reasoning; my code provides the hands.

## My daily workflow

I divide every client project into three zones: green, yellow, and red.

**Green zone:** Tasks I hand off entirely to agents.
- Prospect research before a discovery call.
- Generating the first draft of API documentation from a codebase.
- Writing unit test scaffolding for a new feature.
- Sending polite follow-up emails after an invoice goes unpaid for 14 days.

**Yellow zone:** Tasks where the agent drafts and I edit.
- Long-form technical articles.
- Proposal outlines and pricing tables.
- Code refactoring suggestions.

**Red zone:** Tasks I never let an agent touch.
- Final client deliverables.
- Contract negotiation.
- Any communication that requires tone, nuance, or a promise.

A typical morning looks like this:

1. I wake up to a summary the agent compiled overnight: three new job postings that match my skills, with key requirements extracted and ranked by fit.
2. I pick one and tell the agent to draft a proposal. It pulls my standard rates, relevant case studies, and the client’s stated pain points into a Google Doc.
3. I spend 20 minutes editing the proposal and send it.
4. While I work on billable client code, another agent monitors a client’s staging environment and opens a draft pull request when it detects a documentation mismatch.

## Numbers that actually matter

I used to bill almost exclusively by the hour. Now I bill mostly by project or by deliverable, because agents compress the execution time.

- Proposal writing used to take me three to four hours. With an agent handling research and first draft, I am down to 30 to 45 minutes of review and customization.
- A 20-page technical documentation project used to take two days. The agent generates the first full draft in about 20 minutes. I spend two to three hours editing for accuracy and voice. Total time: under four hours.
- I typically run four to six agent workflows in parallel on a Saturday morning to clear administrative backlog for the coming week.

Because I am not selling hours, my effective rate on agent-assisted work is higher. I charge $120 per hour for strategy and architecture, and I price execution deliverables at a flat rate that reflects the value to the client, not the minutes I spent typing.

## The honest limitation

Agents are confidently wrong about edge cases. I once had an agent pull contact details from the wrong row in a spreadsheet
