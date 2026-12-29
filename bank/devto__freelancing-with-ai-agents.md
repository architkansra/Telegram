# Freelancing with AI agents

# How I Run a Freelance Practice With AI Agents (And Where It Still Breaks)

I landed my first paid gig where an AI agent did 60% of the work for $1,200, and I almost lost the client because I didn't catch the agent's hallucinated API endpoint. That was the week I stopped treating agents as magic and started treating them like junior contractors with no memory and infinite confidence.

Here's what actually works after eighteen months of doing this for clients in SaaS, e-commerce, and two very patient law firms.

## What "agent" means in my workflow

I'm not talking about chatbots. An agent in my stack is a tool-using loop: it reads a spec, calls APIs, writes code, runs tests, and iterates until a condition is met. My go-to setups are Claude with tool use wired to a sandbox, plus OpenAI's assistants for narrower tasks. I orchestrate with a simple Python script plus LangGraph when the task has branching logic. Nothing exotic. No multi-agent swarms unless a client specifically pays for research.

## The three jobs I hand to agents

**1. Boilerplate generation with tests.** I give it a typed interface and a test file. It fills in the implementation. I review the diff. This is where agents shine and where I bill flat.

**2. Data wrangling migrations.** CSV in, schema out, with a validation script. Agents handle the tedious mapping. I own the edge cases.

**3. First-pass documentation.** Agents read my code and draft READMEs. I rewrite the "why" sections because agents only know the "what."

I do not let agents touch client credentials, production databases, or anything with legal exposure. That's a line, not a preference.

## The pricing model that keeps me sane

I charge a flat rate for agent-heavy work, never hourly. A typical "build me a webhook integration" lands at $800–$1,500. My actual agent cost per project runs about $4–$12 in API calls. The margin is the point. If I billed hourly, the agent's speed would punish me.

The trick: I scope ruthlessly. Agents fail on ambiguity. "Make it robust" produces nothing. "Return 422 on missing email, retry once on 5xx, log to Sentry" produces a working handler. I write the spec like I'm writing tests, because I basically am.

## The review step I never skip

Every agent PR goes through a checklist I keep in a text file:

- Does it actually run? (I run it, always)
- Are there new dependencies? (Agents love adding packages)
- Did it invent any APIs or config keys?
- Are error paths handled, or did it only code the happy path?
- Is there a test I didn't ask for that's actually testing nothing?

That last one catches about 30% of agent output. Agents will write `assert result is not None` and call it coverage.

## Where it breaks down

Here's the honest part. Agents are confidently wrong about state. They'll write code that looks right against a spec but silently mishandles concurrency, timezones, or partial failures. I lost a full day once on a race condition the agent introduced in a payment webhook. It wrote clean code. Clean, wrong code.

The other failure mode: clients who want to "just have the AI do it." I now require a discovery call where I explain what the agent will and won't do. If they want fully autonomous delivery with no review, I pass. That work exists, but it's not my work, and the liability lands on whoever shipped it.

## The trade-off I accept

I ship 2–3x faster than I did two years ago. I also spend more time reviewing than writing. My job shifted from author to editor, and editing is where the judgment lives. An agent can generate a solution in seconds. Knowing whether that solution survives a Tuesday afternoon when the upstream API changes shape — that's still human, and it's the part I'm actually paid for.

If you're starting out: pick one boring, repetitive task a week. Write the spec like a test. Let the agent loose in a sandbox. Review every line. Do that ten times and you'll know exactly where your line is.
