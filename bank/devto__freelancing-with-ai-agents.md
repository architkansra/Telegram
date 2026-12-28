# Freelancing with AI agents

# I Doubled My Freelance Output With AI Agents — Here's the Exact Setup

Three months ago I was turning down client work because I was at capacity. Same hour count, same rates, same burnout. Then I stopped treating AI as a chat window and started treating it as a junior contractor with a very narrow job description. That shift is what changed the math.

This is not a "10 prompts to 10x your productivity" post. I'm going to show you the actual agents I run, what I charge for them, and where the whole thing breaks down.

## What I mean by "agent" (not chatbot)

A chatbot answers a question and stops. An agent does a task end to end: it reads an input, makes decisions, calls tools, and hands back a finished artifact. The difference that matters for freelancing: a chatbot saves you minutes, an agent saves you hours.

Concretely, my agents are not fancy. Most are built from the same three pieces:

- A system prompt with a strict role and output format
- Tool access (file system, a browser, or an API)
- A loop that says "did the output meet the spec? if not, retry with feedback"

That's it. No multi-agent orchestration framework. I tried those. They added latency and cost without adding quality.

## The three agents that actually earn money

### 1. The brief-to-outline agent (research and content work)

Clients pay me to write technical content: blog posts, documentation, comparison pages. The slow part was never the writing. It was the research — reading 8-12 sources, extracting claims, finding contradictions, building a structure.

My agent takes a topic and a target audience, then:

1. Searches the web for the top 10 results on that topic
2. Fetches each page, strips boilerplate
3. Extracts: main claims, cited statistics, points of disagreement between sources
4. Produces a structured outline with a "sources used" section and a "claims needing verification" section

I review the outline in 10 minutes instead of spending 90 minutes on research. The client never sees the agent. They see my outline, which I edit heavily.

Cost to run: roughly $0.40-$0.80 per brief in API calls. I bill research as part of a flat project fee, so this is pure margin recovery.

### 2. The code review agent (dev clients)

About half my clients are engineering teams who want a second pair of eyes on PRs before merge. I charge per review, not hourly.

The agent does the mechanical layer:

- Flags functions over 40 lines
- Detects missing error handling on I/O
- Checks that new public functions have tests
- Lists any TODO/FIXME comments added in the diff
- Summarizes what changed in plain English for the PR description

I then read the diff myself for the things the agent can't catch: wrong abstractions, naming that misleads, architecture drift, security implications of the change. That's where the value is. The agent just means I spend 30 minutes per review instead of 90.

### 3. The invoice and follow-up agent (admin)

This one is dumb and profitable. It watches a folder for completed project deliverables, generates an invoice PDF from a template, emails it to the client, and sends a polite follow-up 7 days later if unpaid. It does not negotiate, it does not decide amounts, it does not handle disputes. It just removes the 20 minutes of admin I used to do every Friday.

## My stack

I'm deliberately boring here. Every tool I've added beyond this list died within two weeks.

- **Model:** Claude Sonnet for the research and review agents (good at structured extraction, cheap enough to run per task). GPT-4o for the invoice agent because the template generation is simple and I already had credits.
- **Orchestration:** plain Python scripts with the Anthropic and OpenAI SDKs. No LangChain, no AutoGen. I tried both; they obscured errors and made debugging take longer than the task itself.
- **Scheduling:** cron. Yes, cron. The invoice agent runs at 9am daily. The research agent runs on demand when I trigger it.
- **Storage:** a single SQLite database per client project, plus markdown files in a folder. No vector DB. I tried Pinecone for a week and spent more time on embedding hygiene than on actual work.

## What I charge, honestly

I did not raise rates because of AI. That would be dishonest — clients buy my judgment, not my tooling. What changed:

- I took on 40% more projects per month without working more hours
- My effective hourly rate went up because the same flat fee now takes less of my time
- I stopped saying no to small projects. A $400 doc job used to be not worth the setup time. Now it's 90 minutes of my time plus agent cost, and it's worth it.

If you're wondering whether to tell clients: I tell engineering clients that I use automated tooling as part of my review process, because they'd figure it out anyway and trust matters more than the margin. I don't tell content clients, because the deliverable is mine and the agent is just research scaffolding. Neither group has cared.

## The honest limitation

Here's where the whole setup breaks: **agents fail silently on ambiguity.**

When a task has a clear spec — "extract claims from these 10 pages," "list functions over 40 lines" — agents are reliable. When the task requires judgment about what matters — "is this PR's approach actually good?" "is this research angle worth pursuing?" — agents produce confident, plausible, wrong answers.

I learned this the expensive way. An early version of my research agent, given a vague topic, would hallucinate a coherent outline with fabricated citations. It looked great. I sent it to a client. They asked about a source I had never read. I spent an afternoon embarrassed and fixing it.

The fix was not a better model. The fix was a narrower spec. Every agent I run now has a "what not to do" section in its prompt, a required "uncertainty" field in its output, and a human checkpoint before anything goes to a client. The agent proposes. I dispose.

If you take one thing from this post
