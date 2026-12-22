# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

I resisted AI agents for six months. The demos looked impressive—autonomous loops, multi-step reasoning, tool use—but every time I tried to hand off real client work, something broke. Context got lost. Tone drifted. A research agent hallucinated a statistic that made it into a deliverable.

Then I stopped trying to replace myself and started building agents for the parts that don't require my judgment.

## The Split That Changed Everything

My freelance work breaks down roughly like this:

- **Strategy & client calls** (15%) — I keep this
- **Drafting deliverables** (35%) — agents handle first passes
- **Research & data gathering** (25%) — agents do the heavy lifting
- **Formatting, cleanup, QA** (15%) — agents with strict rules
- **Business admin** (10%) — agents with templates

The 35% drafting and 25% research are where agents save me 12–15 hours a week. The other 40% still needs me.

## My Agent Stack (Specific Tools, Real Costs)

**Primary: Claude + custom prompts via API** — $0.015/1K input, $0.075/1K output. I spend ~$40/month on API calls across all agents.

**Orchestration: n8n self-hosted** — Runs on a $6/month VPS. Handles the multi-step flows: fetch source material → summarize → draft → format → save to Notion.

**Knowledge base: Notion + vector search** — Client style guides, past deliverables, industry references. I use a simple embedding pipeline (sentence-transformers, local) so agents pull relevant context instead of guessing.

**Quality gate: Custom linting rules** — Not AI. Regex and keyword checks for: forbidden phrases, required sections, word count ranges, client-specific terminology. Agents retry until clean.

## Three Agents That Actually Ship

### 1. Research Agent — "Deep Dive"
**Trigger:** I drop a topic in a Notion database with tag `#research-needed`
**Flow:** 
1. Pulls 20–30 sources via SerpAPI ($50/month for 5K searches)
2. Scores relevance by keyword overlap with client brief
3. Extracts quotes, stats, citations into structured JSON
4. Flags contradictions between sources
5. Outputs a 2–3 page brief with inline citations

**Time saved:** 3–4 hours per deep-dive topic. **Failure mode:** Misses paywalled sources. I still manually check 2–3 key references.

### 2. Drafting Agent — "First Pass"
**Trigger:** Research brief marked `#ready-to-draft`
**Flow:**
1. Loads client style guide (voice, structure, forbidden words)
2. Loads 3–5 relevant past deliverables as few-shot examples
3. Generates outline → gets my approval → writes full draft
4. Runs through quality gate (word count, required sections, tone markers)
5. Saves to Notion with status `#needs-human-review`

**Time saved:** 2–3 hours per 2,000-word deliverable. **Failure mode:** Struggles with novel arguments. If the piece needs a new framework, I write the skeleton and let it fill sections.

### 3. Repurposing Agent — "Atomize"
**Trigger:** Final deliverable marked `#published`
**Flow:**
1. Splits into 5–8 LinkedIn posts (hooks, insights, CTAs)
2. Creates 3 Twitter threads
3. Drafts newsletter blurb
4. All formatted to platform character limits with hashtags
5. Saves to content calendar

**Time saved:** 45 minutes per piece. **Failure mode:** Generic hooks. I rewrite the first sentence of every output.

## The Prompt Pattern That Works

Every agent uses the same structure:

```markdown
# Role
You are a [specific role: B2B SaaS content strategist, technical researcher, etc.]

# Context
Client: [name]
Project: [brief description]
Style guide: [link to Notion page]
Relevant examples: [3–5 Notion links]

# Task
[Explicit, step-by-step instructions with decision points]

# Constraints
- Never invent statistics. Mark gaps as [VERIFY: specific claim]
- Use client terminology: [list of 10–15 terms]
- Avoid: [list of 15–20 forbidden phrases]
- Output format: [exact structure]

# Quality Gate
Before finishing, verify:
1. Word count within [range]
2. All required sections present
3. Zero forbidden phrases
4. Citations for every statistic
```

The `[VERIFY:]` tag is critical. Agents output it when uncertain. My review pass is just searching for that tag.

## Where Agents Fail (The Honest Trade-off)

**Context decay over long projects.** An agent that nails a 2,000-word article drifts by section 4 of a 10,000-word white paper. It forgets earlier definitions, contradicts its own framework, repeats examples.

**My fix:** Chunk large projects. Each major section gets its own agent run with the full style guide + previous section summaries. Adds 20% overhead but prevents rewrites.

**The deeper trade-off:** I've become a better editor and a worse writer. When agents handle first drafts, my "writing muscle" atrophies. I now schedule 2 hours weekly writing *without* agents—personal essays, experimental structures, voice practice—just to keep the skill alive.

## Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Billable hours/week | 28 | 28 (same) |
| Non-billable hours/week | 18 | 6 |
| Revenue/hour (effective) | $115 | $185 |
| Client revision rounds | 2.3 avg | 1.1 avg |
| Time to first draft | 4–6 hrs | 45 min |

The revenue jump isn't magic. I reinvested the 12 saved hours into higher-rate strategy work and new client acquisition. The agents just cleared the path.

## Start Small This Week

Don't build an agent army. Pick **one** repetitive task that:
- Has clear success criteria
- Uses reference material you already own
- Takes 2+ hours weekly
- Has low consequence if it fails (internal only)

Build a single prompt + quality gate. Run it 10 times. Measure. Then decide if the next task is worth automating.

My first agent was a transcript cleaner for client calls. Saved 40 minutes per call. Paid for itself in week two. Everything else grew from there.

---

*Want the n8
