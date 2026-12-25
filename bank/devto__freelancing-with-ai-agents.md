# Freelancing with AI agents

# How I Run a Solo Freelance Business With AI Agents (Without Losing the Human Touch)

Last year I invoiced about $94k as a solo freelance developer. About 60% of my delivery hours were spent on tasks I now delegate to AI agents. That number is the honest one — the other 40% is still mine, and probably always will be.

This post is about the actual setup, not the hype. I'll cover which agents I use, how I route work between them, where I draw the line, and the one thing I got wrong for the first three months.

## The Stack I Actually Use

I tested most of the popular agent frameworks before settling on a boring, stable combination. My current stack:

- **Claude Code** for terminal work: refactors, test generation, migration scripts
- **Cursor** with Composer for in-IDE multi-file edits
- **A custom agent built on the OpenAI Agents SDK** that handles client intake emails, proposal drafts, and invoice follow-ups
- **n8n** as the glue — webhooks, scheduled jobs, routing between the above

Total monthly cost: roughly $180 in API credits and subscriptions. The ROI math on that is not close.

## The Workflow That Changed Everything

The big shift was treating agents like junior contractors instead of magic buttons.

I have a `projects/` folder in my home directory with one subfolder per client. Each contains:

```
projects/
  acme-corp/
    brief.md          # what they hired me for
    constraints.md    # stack, deadlines, off-limits areas
    examples/         # code samples, brand assets
    agent-context.md  # the prompt I feed agents for this client
```

Before touching code, I write `agent-context.md`. It's maybe 200-400 words: who the client is, what the codebase looks like, what "done" means, and the three mistakes a new developer would make on this project. That file gets prepended to every agent prompt for that client.

Without it, agents produce generic code. With it, they produce code that fits. The difference is night and day, and it's the single highest-leverage habit I've built.

## Task Routing: What Goes to Which Agent

I route by task shape, not by tool loyalty.

**Claude Code** handles anything where I want to see the diff before committing. Refactors, dependency upgrades, "add tests for this module." I run it in `--dangerously-skip-permissions` mode only in a sandboxed worktree, never on main. It's fast, it reads the whole repo, and the diffs are reviewable.

**Cursor Composer** is for in-flow editing. When I'm already in a file and need a multi-file change — rename a concept across 12 files, update a data model plus its tests plus its API serialization — Composer does it in one pass. The key is being specific about scope: "only change files under `src/models/` and `tests/models/`."

**The custom intake agent** is the boring one that makes money. It watches a dedicated email alias. When a lead comes in, it:

1. Extracts budget, timeline, and technical requirements into structured JSON
2. Scores the lead 1-10 against my `ideal-client.md` criteria
3. Drafts a reply using my proposal template, personalized to their project
4. Drops a summary in my Slack with the draft attached

I review every draft before sending. Takes me about 90 seconds. Previously that loop took 20-30 minutes per lead, and I dropped leads because I was busy with delivery.

**n8n** handles the glue: "when a PR is merged to main on the client's repo, run the test agent, post results to Slack, and if green, notify the client's PM that staging is ready."

## The 40% I Won't Automate

Here's the line I draw:

- **Architecture decisions.** Agents are great at "implement this." They're mediocre at "should we use event sourcing here." I decide.
- **Client communication beyond first contact.** The intake agent drafts; I send. After the kickoff call, I'm the one talking to them. Trust is the product.
- **Pricing.** Never let an agent suggest numbers to a client. I've seen agents anchor low because they optimize for "helpful," not for "sustainable business."
- **Anything touching auth, billing, or data deletion.** Reviewed by me, line by line, every time.

The honest trade-off: this means I'm still the bottleneck on the high-value work. I've considered training a junior developer to take the 40%, but that's a different business decision, not a tooling one.

## The Mistake I Made for Three Months

I spent three months building an elaborate multi-agent orchestration system with LangGraph. Supervisor agent routes to specialist agents (frontend, backend, DevOps, QA). Beautiful architecture. Impressive demo.

In practice: the supervisor agent made wrong routing decisions about 30% of the time. Debugging which agent hallucinated what was harder than just doing the task. And the token costs were brutal — a single feature took $4-8 in API calls, which ate my margin on small projects.

I ripped it out and went back to single-purpose agents with me as the router. Cheaper, faster, debuggable. The lesson: **agents are good at narrow tasks with clear inputs and outputs. They're bad at being managers.**

This is the limitation I want to be honest about. The "autonomous agent team" vision is real in demos and fragile in production. I've been building software for eleven years and I still can't reliably get a multi-agent system to do a two-hour task end-to-end without intervention. If someone tells you otherwise, ask to see their logs.

## Practical Numbers

For a recent 6-week client project (Next.js app, Stripe integration, admin dashboard):

- Total hours billed: 120
- Hours I personally spent: 47
- Hours agents spent (supervised): 73
- My effective rate: went from ~$90/hr to ~$230/hr on that project
- Client satisfaction: they renewed for a second phase

That rate jump isn't because I work faster. It's because I stopped billing for boilerplate and started billing for judgment.

## Getting Started If You Want To Try This

Don't build an agent framework. Start with one agent for one repetitive task.

1. Pick the task you do most often that has the most predictable structure. For me it was "write tests for this function."
2. Write the context file. This is 80% of the value. Spend an hour on it.
3. Run it on three real examples. Read every line of output. Fix the context file based on what's wrong.
4. Only after it's reliable, automate the trigger.
