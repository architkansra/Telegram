# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I resisted AI agents for six months. The demos looked impressive—autonomous loops, tool use, memory—but every time I tried to hand off real client work, something broke. Context got lost. Tone drifted. A deliverable went out with a hallucinated statistic.

Then I stopped treating agents like junior developers and started treating them like specialized contractors with very narrow scopes.

## The Setup That Actually Works

I run three persistent agents through a local orchestration layer (LangGraph + Ollama for privacy, but the pattern works with any framework). Each agent has one job:

**Research Agent** — Pulls documentation, API specs, competitor pricing, and technical constraints. Feeds me a structured brief with citations. I verify the citations; the agent doesn't.

**Drafting Agent** — Takes my approved brief + my voice samples (about 50k words of my past newsletters, proposals, and code comments) and produces a first pass. Not final. First pass.

**Review Agent** — Runs a checklist I wrote: client requirements met? Tone consistent? No unverified claims? Formatting matches the style guide? Flags issues but doesn't fix them.

I do the fixing. That's the boundary.

## Concrete Numbers From the Last 12 Projects

| Task Type | Time Before | Time With Agents | My Time Now |
|-----------|-------------|------------------|-------------|
| Technical proposal (2-3 pages) | 3.5 hrs | 45 min | 25 min |
| API integration research | 2 hrs | 20 min | 10 min |
| Newsletter draft (1,500 words) | 2.5 hrs | 35 min | 20 min |
| Code review summary | 1 hr | 15 min | 8 min |

The "My Time Now" column is what I actually spend: reviewing, correcting, adding the judgment calls agents can't make. The rest is parallelized.

## The Prompt Architecture That Keeps Things Grounded

Each agent gets a system prompt with four non-negotiable sections:

```markdown
## Role
[One sentence. "You are a technical researcher specializing in B2B SaaS API documentation."]

## Constraints
- Never invent statistics. Mark every claim with [VERIFY] or [SOURCE: URL].
- If confidence < 80%, return "UNCERTAIN" instead of guessing.
- Output format: [exact JSON schema or markdown structure]

## Voice Reference
[3-5 paragraphs of my writing on similar topics. Rotated per project.]

## Escalation Triggers
Return control to me immediately if:
- Client-specific context contradicts general knowledge
- Request involves legal/compliance interpretation
- You've looped more than 3 times on the same subtask
```

The escalation triggers are the most important part. They prevent the "confident wrongness" that burns client trust.

## Where This Breaks Down

**Creative strategy.** Agents can't tell you *why* a client should choose Approach A over Approach B when both are technically valid. They can list trade-offs I've fed them, but they can't weigh the client's unspoken politics, budget anxiety, or internal dynamics.

I learned this the hard way on a $40k migration project. The agent produced a flawless technical comparison. The client chose the "worse" option because their CTO's cousin built it. The agent had no access to that context. I did.

**Relationship repair.** When a deliverable misses the mark, the agent can't hop on a call, read the room, and rebuild trust. That's still 100% me.

## The Workflow in Practice

1. **Client brief arrives** → I paste it into the Research Agent with any proprietary docs (NDA-safe, local only)
2. **Research brief returns** → I spend 10 minutes verifying sources, adding context the agent missed
3. **Approved brief → Drafting Agent** → First draft lands in my editor
4. **I edit heavily** → Voice, judgment, client-specific nuance
5. **Edited draft → Review Agent** → Checklist pass/fail
6. **Final polish → Client**

Steps 2 and 4 are where the value lives. The agents compress the mechanical middle.

## Tools I Actually Use (Not Just Tested)

- **Orchestration:** LangGraph (self-hosted) — handles state, loops, human-in-the-loop checkpoints
- **Models:** Llama 3.1 70B for research/drafting, Phi-3.5-mini for review (fast, cheap, good at checklist following)
- **Voice training:** 50k words split into 5 "voice profiles" (proposal, newsletter, technical, conversational, executive summary)
- **Context store:** SQLite + vector index (Chroma) for project-specific memory that persists across sessions
- **Verification:** Custom script that flags [VERIFY] tags and checks citation URLs return 200

Total monthly cost: ~$40 in electricity for local inference. Zero API fees.

## One Honest Trade-off

**Setup time is real.** The first project with this system took *longer* than doing it manually. Building the voice profiles, tuning the escalation triggers, debugging the orchestration graph—probably 15 hours upfront.

Project 2 saved 2 hours. Project 5 saved 6. Project 12 saves the 40% you see in the table.

If you bill hourly, this math only works if you reinvest the time into higher-rate work (strategy, architecture, client acquisition) or take on more volume. If you just want to work less, the economics get murky.

## What I'd Tell My Past Self

Start with one agent. One narrow task. Write the escalation triggers first. Don't build a framework—build a solution for the specific thing eating your Tuesday afternoons.

The agents don't replace the work that makes you expensive. They clear the brush so you can see the work that does.
