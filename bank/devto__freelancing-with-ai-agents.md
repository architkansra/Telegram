# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I've been freelancing full-time for six years. Last year, I started delegating specific slices of my workflow to AI agents—not chat prompts, but persistent agents with memory, tool access, and defined scopes. They now handle roughly 40% of my billable hours. My clients don't know, and honestly, they shouldn't need to.

Here's the actual setup, what broke, and what I'd do differently.

## The Agent Architecture

I run three agents through a local orchestration layer (I use LangGraph, but n8n or even a cron + Python script works). Each agent has a narrow mandate:

**Agent 1: Proposal Drafter**
- Input: Client brief, my rate card, past proposal templates
- Output: 80% complete proposal with pricing tiers, timeline, and risk sections pre-filled
- Tools: Google Docs API, Notion database of past proposals, pricing spreadsheet
- Human touch: I rewrite the "approach" section and adjust pricing. Takes 15 minutes vs. 90.

**Agent 2: Code Review Prep**
- Input: PR diff, repo conventions (stored as markdown), my personal style guide
- Output: Annotated diff with categorized comments: blocking, suggested, nitpick
- Tools: GitHub API, tree-sitter for AST parsing, vector store of past review patterns
- Human touch: I dismiss false positives and add architectural context. Cuts review time from 45 minutes to 12.

**Agent 3: Status Report Compiler**
- Input: Git commits, Linear/Jira tickets, Slack threads (via export), calendar events
- Output: Weekly client update: shipped, blocked, next week, risks
- Tools: Linear API, GitHub API, Google Calendar, local LLM for summarization
- Human touch: I add the "so what" narrative. Clients get better updates; I spend 5 minutes instead of 30.

## The Stack That Actually Works

| Component | Tool | Why |
|-----------|------|-----|
| Orchestration | LangGraph (self-hosted) | Stateful, retry logic, human-in-the-loop checkpoints |
| LLM | Mixtral 8x7B (local via Ollama) + GPT-4o for final polish | Cost control on volume, quality on client-facing output |
| Memory | ChromaDB + SQLite | Vector search for context, structured for rates/templates |
| Observability | LangSmith (free tier) | Debugging agent loops when they hallucinate a ticket number |

Total monthly cost: ~$40 in API calls + $0 for local inference. I'd spend that on coffee anyway.

## Concrete Numbers From My Last Quarter

- **Proposals sent**: 23 (agent drafted 18, I wrote 5 from scratch for strategic accounts)
- **Win rate**: 35% agent-assisted vs. 40% manual — within noise
- **Code reviews**: 142 PRs, agent pre-reviewed 117
- **False positive rate**: 23% on "nitpick" category, 8% on "blocking" — I still read every blocking comment
- **Status reports**: 52 weekly updates, zero missed deadlines
- **Time saved**: ~38 hours/month billable equivalent

The win rate dip on agent-assisted proposals is real. I suspect it's because the "approach" section—where I demonstrate I understand their specific problem—gets too templated. I now force myself to rewrite that section entirely. The 5% difference pays for itself in reputation.

## What Broke (And How I Fixed It)

**Problem 1: The agent invented a dependency.**
Agent 2 flagged a "missing error boundary" on a component that already had one—three files up the tree. It didn't trace the import chain.
*Fix*: Added a pre-step that builds a component dependency graph using `madge`. Agent now gets the graph as context.

**Problem 2: Proposal agent leaked a past client's name.**
Vector search pulled a template with `[CLIENT_NAME]` unredacted. The agent treated it as a variable pattern.
*Fix*: Added a PII scrubber step before anything hits the vector store. Also: never store raw proposals. Store sanitized templates only.

**Problem 3: Status reports sounded robotic.**
Clients noticed. One asked, "Are you okay? Your updates feel different."
*Fix*: I now write a 3-sentence "human layer" at the top of every report. The agent handles the bullet list. The hybrid voice works.

## The Honest Trade-Off

**You lose the forcing function of doing it yourself.**

Writing a proposal from scratch forces you to re-understand the client's problem. Pre-reviewing code forces you to hold the architecture in your head. Compiling status reports forces you to synthesize what actually mattered this week.

When agents do the first pass, you skip the cognitive work. You become an editor, not a creator. For commoditized work (status reports, boilerplate reviews), that's fine. For high-leverage work (pricing strategy, architectural decisions, relationship repair), it's dangerous.

My rule now: **if the output goes to a client without my substantive rewrite, the agent doesn't touch it.** Proposals get rewritten. Code reviews get verified. Status reports get a human layer. The agent is a compressor, not a replacement.

## How to Start Without Overbuilding

1. **Pick one repetitive deliverable** you produce weekly. Status reports. Invoice summaries. Changelogs.
2. **Write the prompt as a spec**, not a request. Define input schema, output schema, failure modes. "If ticket ID missing, flag — don't guess."
3. **Run it manually 10 times**. Copy-paste inputs, inspect outputs, log failure rate. Don't automate yet.
4. **Add one tool at a time**. First: read from Notion. Then: write to Google Docs. Then: post to Slack.
5. **Build the human checkpoint**. A Slack message to you: "Draft ready. Review?" You approve, it ships.

Took me six weeks to get the first agent to "trustworthy." The second took ten days. The third took three.

## What I'd Tell My Past Self

Don't build a "freelance assistant." Build a **proposal drafter**. Build a **review pre-processor**. Build a **report compiler**. Narrow agents with clear contracts beat one general agent every time.

And keep doing the work yourself once a month. Write a proposal from scratch. Review a PR without the prep. Feel the friction. That's how you know what to automate next—and what to never automate.
