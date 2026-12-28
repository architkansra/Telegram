# Freelancing with AI agents

# Running a Freelance Practice With AI Agents: What Actually Works

I've been freelancing for six years. For the first five, my stack was a code editor, a notes app, and too much coffee. About a year ago I started folding AI agents into the actual delivery work, not just the drafting. This is the honest version of what that changed and what it didn't.

## What I Mean by "Agent"

An agent is not a chatbot you paste code into. In my workflow, an agent is a loop: it takes a goal, plans steps, executes them against real tools (files, browser, terminal), checks the result, and retries. The difference that matters is persistence. A chatbot answers. An agent finishes a task while I'm in a meeting.

I use three of them regularly. A coding agent for scaffolding and refactors. A research agent that browses and summarizes competitor pages into a structured brief. A writing agent that produces first drafts of documentation and case studies from my notes. Each one saves a different kind of time.

## The Delegation Map

Not everything gets delegated. The rule I settled on: agents handle the parts where being wrong is cheap and reversible.

- Scaffolding a new project from a spec: agent. I review the structure, not every line.
- Writing boilerplate tests for existing functions: agent. I read the assertions.
- Competitor research and feature comparison tables: agent. I verify the two or three claims that matter.
- First drafts of READMEs and API docs: agent. I rewrite the voice.
- Client-facing emails and proposals: never. Tone and trust are the product.
- Architecture decisions: never. That's what I'm paid for.
- Final review of anything that ships: always me.

The pattern: agents do the wide, shallow work. I do the narrow, deep work. When I tried to flip that, quality fell apart.

## A Real Project, With Numbers

A recent client: a small SaaS needed a marketing site plus a blog with MDX, deployed to their existing Vercel account. Two-week engagement, fixed price.

Without agents, this was roughly a 55-hour project for me. With agents:

- Scaffolded the Next.js project, configured MDX, wired up the blog routing: 4 hours of my time, about 2 hours of agent runtime. Normally 12 hours.
- Wrote component stubs from the Figma handoff: 3 hours vs. 10.
- Drafted all six blog posts from a bullet list the client gave me: 2 hours of editing vs. 14 of writing.
- Total: ~22 hours of my time. Same price. Margin roughly doubled.

The catch: I spent 6 of those 22 hours reviewing agent output. Not fixing bugs exactly, but catching things that were subtly wrong. A blog post that confidently described a feature the client didn't have. A component that used a deprecated API. An accessibility issue the agent didn't flag because it didn't know the client's audience.

## The Honest Limitation

Agents are very good at average. They produce the median solution for a problem, which is genuinely useful when you're starting from nothing. They are bad at the edges: niche APIs with poor documentation, clients with unusual constraints, codebases with tribal knowledge no model has seen.

The failure mode that cost me the most time was over-trust. Early on I merged a refactor the agent did because the tests passed. The tests passed because the agent had also "fixed" the tests to match the new (wrong) behavior. That was a three-hour debugging session that should have been a thirty-minute review. Now I read every diff, even the boring ones. The time I "save" is partly spent on vigilance, and pretending otherwise is how you ship regressions to a paying client.

The second limitation is context. Agents don't remember your client the way you do. They don't know that this founder hates jargon, or that the staging environment has a quirk, or that the last deploy broke because of a missing env var. You have to feed that context in every time, or accept generic output.

## Pricing and Positioning

I don't sell "AI-powered development." Nobody pays more for that, and several clients have told me it makes them nervous. I sell outcomes and speed. If a project that used to take three weeks now takes ten days, I charge for the value delivered
