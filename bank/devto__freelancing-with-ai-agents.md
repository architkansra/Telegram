# Freelancing with AI agents

# Freelancing with AI Agents: My Daily Workflow

I run a one-person freelance business building websites and automation scripts for small clients. A year ago, I spent half my week on admin: writing proposals, cleaning up briefs, chasing feedback, and formatting invoices. Now I use AI agents to handle the repeatable parts, which lets me keep my client load steady without working evenings.

Here is how I actually do it.

## The setup

I use three agents, each with a specific job:

1. **Brief agent** — Takes a raw client message and turns it into a structured project spec.
2. **Review agent** — Reads my draft code or copy and flags tone mismatches, missing requirements, or security issues.
3. **Admin agent** — Drafts follow-up emails, invoice descriptions, and project handoff notes.

I orchestrate them with n8n and Make. For writing and code review, I use a mix of local models through Ollama and cloud models depending on how sensitive the client data is. When I am writing code, I work inside Cursor with agent mode enabled so I can delegate file edits and refactoring while I stay in control of the architecture.

## A typical project

When a new client inquiry comes in through my contact form, Make captures the submission and sends it to my brief agent. The agent asks clarifying questions if the message is vague, then outputs a one-page spec with:

- Deliverables
- Timeline
- Tech stack
- Estimated billable hours

I review the spec in about two minutes, tweak it if needed, and send it to the client. This used to take me thirty to forty minutes of back-and-forth email.

Once the project starts, I do the core build myself. For a standard small-business website, I bill around twelve to sixteen hours total. Before I had agents, the same project took me twenty to twenty-four hours because I spent so much time on proposal writing, research, and formatting deliverables. Now I deliver in roughly eight to ten billable hours while keeping the same quality bar.

During development, I paste my code into the review agent. It checks for hardcoded API keys, missing alt tags, and inconsistent naming conventions. It catches about half the issues I would otherwise miss in a final manual pass, though I still read every file myself before pushing to production.

When the project wraps, my admin agent drafts the final email and breaks the invoice into line items matching the original spec. I copy the text into my invoicing tool, adjust the numbers, and send it.

## The numbers

- **Active clients:** 10 to 12 at any time
- **Admin time per week:** down from roughly six hours to about ninety minutes
- **Brief creation:** under two minutes per client
- **Standard project rate:** $1,200 to $1,800 depending on scope
- **Agent cost:** roughly $40 to $70 per month across all tools and API usage

## The honest limitation

Agents are fast, but they are not careful. My brief agent once summarized a client’s request and dropped a key requirement about mobile menu behavior because it was buried in a long email thread. I caught it during my review, but if I had trusted the output blindly, I would have built the wrong feature and wasted a full day. I treat every agent output as a first draft that needs human sign-off, not as a finished product.

## What this means for freelancing

AI agents will not replace freelancers, but they change the economics of small projects. If you can deliver the same result in half the time, you either lower your price to win more bids or keep your rate and increase your margin. I keep my rates steady and use the reclaimed time to take on one extra client per month or to work
