# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last month I billed 140 hours. Roughly 55 of those hours never touched my keyboard.

I'm not talking about Grammarly suggestions or Copilot autocomplete. I mean actual agents—autonomous loops that plan, execute, and iterate on deliverables while I sleep, eat, or work on the high-value stuff clients actually pay premium rates for.

Here's the system, the tools, the numbers, and the one place it still breaks.

---

## The Architecture: Three Agent Types, One Orchestrator

I run everything through a local orchestrator (LangGraph + FastAPI on a Mac Studio M2 Ultra). Three agent categories handle distinct work streams:

### 1. Research & Synthesis Agents
**Tools:** Firecrawl for scraping, Jina AI for extraction, local Llama-3.1-70B for synthesis  
**Trigger:** New project brief lands in Notion → webhook fires → agent spins up

**Concrete example:** Client needs competitive analysis for a B2B SaaS pricing page. Agent:
- Scrapes 47 competitor pricing pages (Firecrawl, 12 min)
- Extracts feature matrices, price points, positioning copy (Jina, 8 min)
- Synthesizes into a 12-page Notion doc with tables, screenshots, and "steal this" recommendations (Llama, 3 min)
- Posts summary to Slack, tags me for review

**My time:** 15 minutes review vs. 6-8 hours manual. **Accuracy:** ~92% on first pass. I fix hallucinated feature claims (usually 2-3 per run) and add strategic context the model misses.

### 2. Drafting & Production Agents
**Tools:** Cursor + custom prompts, GPT-4o for long-form, Claude 3.5 Sonnet for code  
**Trigger:** Approved outline in Notion → agent claims task → delivers to shared Google Drive folder

**Concrete example:** Technical blog post series (8 posts, 2,500 words each). Agent:
- Reads style guide (500 tokens in context)
- Generates outline with H2s, target keywords, internal link opportunities
- Writes full drafts in markdown with code blocks, alt text, meta descriptions
- Runs against custom lint: readability > 60, passive voice < 8%, zero "delve/tapestry/leverage" flags
- Commits to git branch, opens PR

**My time:** 45 minutes editing all 8 posts vs. 24+ hours writing. **Cost:** ~$12 in API calls. **Client feedback:** "Best technical content we've had in two years."

### 3. QA & Delivery Agents
**Tools:** Playwright + custom test suites, Notion API, Gmail API  
**Trigger:** PR merged → agent runs full pipeline

**Concrete example:** Delivering a Notion workspace build (databases, automations, dashboards). Agent:
- Spins up headless browser, tests every formula, rollup, filter, button
- Screenshots each view at mobile/desktop breakpoints
- Generates client-facing Loom script with timestamps
- Packages deliverables: Notion duplicate link, 15-min walkthrough video, maintenance checklist
- Sends formatted handoff email with my signature block

**My time:** Zero. **Failure rate:** ~3% (usually Notion API rate limits). Agent retries with exponential backoff, alerts me only on persistent failure.

---

## The Orchestrator: How They Talk to Each Other

```python
# Simplified LangGraph state graph
class FreelanceState(TypedDict):
    project_id: str
    brief: dict
    research: dict | None
    drafts: list[dict] | None
    qa_results: dict | None
    status: Literal["research", "drafting", "qa", "delivered", "blocked"]

workflow = StateGraph(FreelanceState)
workflow.add_node("research", research_agent)
workflow.add_node("drafting", drafting_agent)
workflow.add_node("qa", qa_agent)
workflow.add_edge("research", "drafting")
workflow.add_edge("drafting", "qa")
workflow.add_conditional_edges("qa", route_after_qa)
```

Each agent writes structured JSON to a shared PostgreSQL database. I built a dead-simple dashboard (Next.js + Tailwind) showing every project's stage, token costs, and "human review needed" flags.

**Monthly infra cost:** $47 (Vercel Pro + Supabase Pro + API credits). **Time to build:** Three weekends.

---

## What Clients Don't Know (And Don't Need To)

I don't hide the AI usage. My contracts include a clause: "Contractor may use automated tools to accelerate delivery. All deliverables reviewed by contractor before submission."

Zero clients have objected. Two have asked for the stack—I sent them a sanitized diagram.

The trust anchor: **I review every deliverable.** The agents produce 85-95% complete work. I catch the 5-15% that's wrong, generic, or strategically off. That review *is* the value.

---

## The Honest Limitation: Context Rot

Here's where it breaks.

Agents don't remember the client's CEO hates the word "seamless." They don't know the unpublished pivot that makes last quarter's positioning obsolete. They can't read the room on a 30-minute discovery call where the real budget is 40% higher than stated.

**Context rot** compounds across projects. After ~6 weeks on a retainer, my research agents start hallucinating stale constraints. Drafting agents drift toward generic "best practices" instead of the client's actual voice.

**My fix:** Monthly "context refresh" sessions. I feed the agents:
- 3 newest Loom calls (transcribed via Whisper)
- Updated brand doc (I maintain this manually)
- 5 latest customer support tickets (exported from Intercom)
- My own 200-word "strategic note" on what's changing

Cost: 90 minutes/month per retainer client. Without it, quality drops measurably by week 8.

---

## Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Avg. project turnaround | 11 days | 4 days |
| Billable hours/month | 110 | 140 |
| Effective hourly rate | $185 | $290 |
| Client revision rounds | 3.2 | 1.1 |
| Time on "grunt work" | 65% | 18% |

**Effective hourly rate** =
