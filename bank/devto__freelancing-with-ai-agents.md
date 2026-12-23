# Freelancing with AI agents

# How I Use AI Agents to Deliver Freelance Work Faster (Without Losing Quality)

I've been freelancing on Upwork for about four years. Eighteen months ago I started building small agent workflows into my delivery process, and my weekly billable hours went from 32 to roughly 50 without adding more working days. The money side improved too, but the bigger change was that I stopped turning down projects I would have skipped before.

This isn't a post about replacing your brain with a bot. It's about where agents actually save time in real client work, and where they'll quietly ruin you if you trust them too far.

## The three places agents earn their keep

### 1. First drafts of structured deliverables

The biggest time sink in my work isn't thinking. It's producing the first 80% of a deliverable that follows a pattern I've done before. API integration docs, migration checklists, test plans, README scaffolding, data mapping spreadsheets.

I built a small agent in Claude's agent SDK that takes a client's repo or spec, asks me three clarifying questions, then generates a structured first draft. It writes to markdown files in a folder I review. The key word is first draft. I never send agent output to a client. I treat it like a junior dev's pull request.

For a typical API integration doc, my drafting time went from four hours to about forty minutes, and most of that forty minutes is reading and correcting. The agent gets the structure right. It gets the tone wrong about half the time, and it invents endpoint parameters roughly one in five runs. That last part matters, which I'll get to.

### 2. Research and synthesis across many sources

Clients hire me for opinions, not just code. That means reading. A lot of reading. Specs, competitor docs, library changelogs, Stack Overflow threads, GitHub issues.

I use an agent with web search and a retrieval tool to gather and summarize. I give it a specific question, not a vague topic. "What are the known limitations of Redis Stream consumer groups when running across multiple Redis Cluster shards?" gets me a useful three-page synthesis with links. "Tell me about Redis" gets me garbage.

The discipline here is writing good questions. I keep a file of prompt templates I've refined over months. Each one has a specific output format and a "what to ignore" section. That second part is what keeps the agent from padding responses with irrelevant context.

### 3. Repetitive code transformation

Renaming conventions across a codebase. Converting a REST API to GraphQL resolvers. Migrating from one ORM to another. These are mechanical tasks that eat an afternoon and produce no insight.

I use Cursor with custom agent rules for codebase-wide edits, and for bigger migrations I write a one-off agent using the OpenAI Agents SDK with file system tools. The agent reads files, proposes changes, and applies them one at a time with a diff I approve. It's slow by design. Speed without review is how you ship bugs that take a week to find.

## The tools I actually use

I'm not loyal to any single stack. Here's what's in rotation:

- **Claude agent SDK** for document and research agents. Strong at following structured output formats. Weak at knowing when to stop researching.
- **OpenAI Agents SDK** for codebase agents. Better tool calling reliability in my experience, though the two converge.
- **Cursor** for in-editor agent edits with human-in-the-loop approval.
- **Aider** for terminal-based refactoring sessions when I want to see every diff.
- **LangSmith** for tracing when an agent misbehaves and I need to find which tool call went wrong. This is non-optional. Without tracing you're debugging blind.

I use LangSmith even for small agents. The cost is low and the first time you catch an agent calling the wrong tool three steps deep, you'll never skip tracing again.

## The honest limitation

Here's the trade-off nobody selling courses mentions. Agents are confident. They produce output that looks finished, sounds professional, and is wrong in ways that take longer to find than doing it yourself would have.

I caught an agent writing an integration guide that referenced an endpoint that doesn't exist. The endpoint name was plausible, followed naming conventions, and appeared in two other sentences as supporting detail. If I'd shipped that, the client would have spent a day debugging before telling me. The failure mode isn't obvious errors. It's errors that look like competence.

My response to this isn't to stop using agents. It's to keep a checklist of verification steps that I run on every deliverable regardless of who produced it. For code: tests pass, types check, manual smoke test on the main path. For docs: every code sample runs, every endpoint name verified against the actual spec, every link clicked. For research: every claim traced to a source I opened myself.

This verification step is where I spend the time I saved. Net effect is still positive, but it's not the tenfold productivity multiplier that gets posted on social media. More like 1.5x to 2x, sustained, with less exhaustion at the end of the day.

## Getting started if you haven't yet

Don't build a general-purpose agent. Pick one repetitive task you do weekly and automate that specific thing. For me it was generating test plans from feature specs. I wrote a prompt, iterated on it for two weeks, and now it takes five minutes instead of an hour.

Then add tracing before you add complexity. Then add verification steps before you add scope. The order matters because each layer depends on the previous one working.

The freelancers who will struggle over the next few years aren't the ones who don't use agents. They're the ones who use them without building verification habits, and who ship agent output as if it were their own work. Clients pay for judgment. The agent provides speed. Keeping those separate is the whole job.
