# Freelancing with AI agents

# How I Freelance With AI Agents (And Charge For The Output, Not The Hours)

I started treating AI agents like junior contractors about a year into my freelance practice, and it changed two numbers that matter: my effective hourly rate went from roughly $45 to $120, and my weekly billable output went from about 25 hours of work to roughly 9 hours of my own attention. The rest is orchestration.

This is not a "ChatGPT writes your emails" piece. I'm talking about agents that take a task, break it into steps, use tools, and hand back a finished artifact. The difference matters because clients pay for artifacts, not prompts.

## What I Mean by "Agent" vs. "Chatbot"

A chatbot answers. An agent acts.

When I say agent, I mean a system that can: receive a goal, plan sub-tasks, call tools (search, code execution, file I/O, APIs), check its own intermediate output, and loop until it hits a defined stopping condition. Claude Code running in my terminal is an agent. A LangChain script with tool use is an agent. Cursor's composer mode is an agent. ChatGPT in a browser tab is not — it's a very good autocomplete.

The distinction matters commercially. A chatbot makes you faster at typing. An agent replaces the middle of a workflow. My clients don't care which one I used; they care that the deliverable is correct and on time.

## My Actual Stack

I keep this deliberately boring:

- **Claude Code** for code-heavy tasks: refactors, test generation, boilerplate scaffolding, docstring passes.
- **A custom Python script** (about 180 lines) wrapping the Anthropic API with tool use: web search via Tavily, file reads, and a structured JSON output schema. This handles research and content tasks.
- **Cursor** for interactive editing when I want a human in the loop per file.
- **n8n** for the boring glue: when a GitHub PR opens, trigger an agent to write a draft changelog, post it to a Slack channel, log the task in Notion.
- **Stripe + Lemon Squeezy** for billing, unchanged. The agents don't touch money.

I rejected AutoGPT-style fully autonomous loops early on. They drift. A scoped agent with a clear deliverable and a human checkpoint beats a "do anything" loop every time in client work.

## A Concrete Project: The SEO Content Retainer

One client pays me $2,800/month for 8 long-form articles. Here's the actual division of labor:

1. I spend 20 minutes per article on a brief: target keyword, audience, angle, internal links, tone reference.
2. The research agent (my Python script) spends 4 minutes searching, pulling 6-10 sources, extracting quotes, and producing a structured outline with citations.
3. I review the outline for 5 minutes. I kill or redirect angles here. This checkpoint is the single biggest quality lever.
4. The drafting agent writes the article in about 90 seconds. I read it once, fix tone, add a personal anecdote (clients can tell), and ship.

Total my time per article: roughly 45 minutes. At $350/article that's an effective $466/hour on that slice of work. Before agents, the same article took 4 hours at $87/hour.

The client never asked whether I used AI. I disclosed it in the contract because I'd rather have that conversation on my terms than theirs.

## Where I Charge More, Not Less

This is the part people get wrong. Agents don't mean discounting. They mean margin.

I stopped selling "hours of writing" and started selling "articles that rank." The price didn't drop; my cost basis did. I also started offering a second tier: a $4,500/month package that includes the 8 articles plus a monthly technical SEO audit agent run across their site, with a human-reviewed report. That tier exists because an agent can crawl 400 pages in 12 minutes while I do the interpretation.

The honest framing with clients: "You're paying for judgment, not keystrokes. The agent handles the keystrokes faster than a human, so I can spend my time on strategy."

## The Honest Limitation

Here's the trade-off nobody puts in the headline: **agents multiply your error rate if your spec is vague.**

A human writer with a fuzzy brief will ask clarifying questions. An agent will confidently produce 2,000 words of plausible garbage and you'll ship it if you're not careful. My failure mode in month two was approving agent output too fast and getting a rewrite request that ate the time savings.

The fix was boring: tighter briefs, a mandatory 5-minute outline review before drafting, and a checklist I run on every deliverable (facts verified against source, links tested, claims scoped to what the source actually says, no invented statistics). The checklist added 7 minutes. It saved me a 4-hour rewrite twice in one month.

The second limitation: client confidentiality. I run agents locally or through enterprise-tier APIs with zero-retention settings. I do not paste client code into consumer chatbots. I have lost two prospective clients who wanted me to use their preferred cheap tooling; I passed. Reputation compounds; a leaked codebase doesn't.

## How To Start Without Breaking Your Practice

1. Pick one repeatable deliverable you produce at least weekly. Not your whole business. One.
2. Write the spec for it as if handing it to a competent stranger: inputs, format, examples of good and bad, stopping condition.
3. Build or buy one agent for that deliverable. Run it in parallel with your manual process for 4-6 deliveries. Compare.
4. Only cut the manual process when the agent's output needs less than 20% rework.
5. Raise your price on the next client, not the current one. Current clients hired you at the old rate; let them keep it while you bank the margin.

The last step is the one people skip and then wonder why agents "didn't change their income." The money isn't in the tool. The money is in repricing the output.
