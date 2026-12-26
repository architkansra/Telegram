# Freelancing with AI agents

# I've Been Running Freelance Projects with AI Agents for Months — Here's What Actually Works

I've been building and refining a workflow where AI agents handle significant portions of freelance deliverables. Not the "AI writes everything and you collect the check" fantasy — that doesn't survive contact with real clients. What works is a specific division of labor between what I do and what agents do, with clear boundaries I've learned through trial and error.

Here's the breakdown.

## The Setup

I run three tools in parallel depending on the project phase:

- **Claude** (via API) for drafting long-form content, restructuring client documents, and generating first-pass code
- **GPT-4 with code interpreter** for data analysis tasks, spreadsheet manipulation, and quick prototyping
- **Custom agents** built with LangChain for repetitive tasks I do across multiple clients (metadata generation, schema validation, QA checklists)

Each project gets a system prompt that encodes the client's brand voice, technical constraints, and deliverable format. I keep these prompts versioned in a git repo. When a client says "this doesn't sound like us anymore," I update the prompt and regenerate rather than manually editing every paragraph.

## What Agents Handle Well

**First drafts of technical documentation.** I give the agent a bullet-point outline, the client's existing docs for tone reference, and specific constraints (word count, reading level, code examples in a specific language). The first draft comes back in 30-60 seconds. I spend 15-20 minutes editing it down. Without agents, the same task takes me 2-3 hours of staring at a blank page.

**Data cleaning and transformation.** Client sends a messy CSV. Agent writes the pandas script, I review the logic, run it, spot-check 20 rows manually, deliver. What used to be a billing headache becomes a 20-minute task.

**SEO metadata at scale.** A client with 400 blog posts needs unique title tags and meta descriptions. I built a script that batches through them in chunks of 50, passing each post's content and existing metadata to Claude with strict character limits. Total cost: about $4 in API calls. Time: 45 minutes including review.

**Code review checklists.** Before delivering code, I run it through an agent prompted to check for: hardcoded values that should be config, missing error handling on network calls, inconsistent naming conventions, and any logic that doesn't match the stated requirements. It catches about 80% of what I'd catch manually. The remaining 20% is domain-specific knowledge the agent doesn't have.

## What Still Requires Me

- Client communication beyond delivery. Agents can draft emails, but I always read and rewrite them. The stakes are too high for subtle tone errors.
- Architectural decisions. Which database, which framework, which tradeoff between speed and maintainability — these require judgment grounded in the client's actual constraints and organizational context.
- Quality assurance on anything client-facing. I review every deliverable line by line before it goes out. The agent's output is a draft, never a final product.
- Scoping and pricing. I've watched other freelancers try to automate this and watched them underprice themselves into unsustainability.

## The Honest Trade-Off

My income per hour went up significantly, but my skill at certain manual tasks degraded. I noticed it after about three months — I sat down to write a first draft without agent assistance and found it noticeably harder than I remembered. The editing muscle stayed sharp; the generative muscle weakened.

I now deliberately do one manual task per week — writing a blog post from scratch, hand-coding a small feature — to keep that baseline alive. It costs me a few hours weekly. I consider it professional insurance.

## The Workflow in Practice

Here's a concrete example from a recent project:

1. **Client brief arrives.** I spend 30 minutes reading it, noting ambiguities, drafting clarifying questions.
2. **I write the project plan** — deliverables, milestones, technical approach. This stays fully manual. It's the contract between me and the client.
3. **Agent generates first pass** of each deliverable using the project-specific system prompt.
4. **I review, edit, and restructure.** Usually 40-50% of the agent's draft survives into the final version, but it's a much faster 50% than starting cold.
5. **I run the QA agent** against the deliverable to catch issues I might have missed.
6. **Final manual review.** I read everything. No exceptions.

The total time on this project was roughly 40% of what I'd estimate the same scope would take without agents. My rate didn't change. That's the margin gain.

## Getting Started If You Want to Try

Don't build custom agents on day one. Start by:

1. Picking one repetitive task you do on every project
2. Writing a detailed prompt that encodes your standards for that task
3. Testing it against 5-10 past examples where you know the output should look a certain way
4. Iterating the prompt until the output is usable with light editing

Once that works reliably, move to the next task. Build up your library of prompts and workflows gradually. The freelancers who fail with this approach are the ones who try to automate everything at once and end up with a system they don't trust.

The freelancers who succeed treat agents the way a senior engineer treats a junior developer: useful for volume, but everything gets reviewed before it ships.
