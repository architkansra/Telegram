# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last year I billed 1,840 hours. Roughly 730 of those hours never touched my keyboard.

I'm not talking about Grammarly suggestions or ChatGPT prompts. I mean actual agents—autonomous loops that plan, execute, and iterate on deliverables while I sleep, eat, or work on the high-leverage stuff clients actually pay premium rates for.

Here's the system, the tools, and the one thing that still forces me to stay involved.

---

## The Architecture: Three Agent Types, One Orchestrator

I run three specialized agents through a single orchestrator (LangGraph, self-hosted on a $40/month Hetzner VPS). Each agent has a distinct contract with me:

**Research Agent** — Takes a client brief, crawls 50–200 sources (competitor sites, Reddit threads, API docs, PDF whitepapers), extracts structured insights, and outputs a ranked briefing document with citations. Average runtime: 12 minutes. Cost: ~$0.80 in API calls (GPT-4o-mini for extraction, Claude 3.5 Sonnet for synthesis).

**Drafting Agent** — Receives the briefing doc + my style guide (a 2,000-token markdown file with voice rules, formatting preferences, banned phrases) and produces a complete first draft. For a 2,500-word technical article: 4 minutes, $1.20. For a 50-page API specification: 18 minutes, $3.40.

**QA Agent** — Runs the draft through a checklist: factual claims verified against sources, tone compliance, formatting consistency, broken link detection, SEO keyword coverage. Flags issues with line numbers. Runtime: 2 minutes, $0.30.

The orchestrator handles retries, human-in-the-loop gates, and version control. I review the QA report, make surgical edits (usually 15–30 minutes), and ship.

---

## The Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Avg. article turnaround | 6.2 hours | 1.8 hours |
| Research time per project | 3–4 hours | 12 minutes |
| Revision rounds per client | 2.3 | 0.7 |
| Monthly API spend | $0 | $180–$220 |
| Effective hourly rate | $145 | $380 |

The rate jump isn't magic. It's math: I shifted 70% of my time from *production* to *direction*. Clients pay for judgment, not keystrokes.

---

## The Style Guide Is the Real Product

The agents are commodities. My style guide is the moat.

It's a living document with sections like:

```markdown
## Voice Rules
- Never use "delve," "tapestry," "landscape," "unlock," "leverage" as a verb
- Prefer "use" over "utilize," "start" over "initiate"
- One metaphor per 1,500 words maximum
- Contractions required. No "it is" where "it's" fits.

## Structure Rules
- Lead with the concrete outcome, not the process
- Every H2 must answer a specific reader question
- Code blocks: language tag required, max 50 lines
- Tables over bullet lists for comparisons

## Client-Specific Overrides
- Client A: British spelling, no Oxford comma
- Client B: First-person plural ("we"), C-suite audience
- Client C: Tutorial format, every step reproducible
```

I update this weekly based on editor feedback. The QA agent enforces it automatically. When a new client onboards, I spend 90 minutes converting their brand guide into this format. That investment pays off on project two.

---

## Where the System Breaks (The Honest Trade-off)

**Agents cannot interview stakeholders.**

I learned this the hard way on a $12K engagement for a Series B fintech. The brief said "document our new partner API." The research agent crawled their public docs, GitHub repos, and changelogs. The drafting agent produced 40 pages of technically accurate, beautifully formatted specification.

The client's CTO rejected it in a 14-minute call: "This describes what the API *does*. I needed you to discover what partners *actually need*—which endpoints they'll never use, which auth flows confuse them, what the support team wishes existed."

Three days of human interviews would have caught that. The agents had zero access to tribal knowledge, Slack history, or the "why" behind decisions.

**Now I build a mandatory discovery phase into every contract: 2–3 hours of recorded stakeholder calls before any agent runs.** The transcripts feed the research agent as primary sources. Cost: 3 hours of my time. Value: prevents the "technically perfect, strategically useless" delivery that kills referrals.

---

## Tools I Actually Use (Not Just Mention)

**Orchestration:** LangGraph (self-hosted). Tried LangChain's hosted offering—latency spikes killed the async feel. Self-hosted gives me deterministic 200ms router hops.

**Models:** GPT-4o-mini for high-volume extraction (cheap, fast, 128k context). Claude 3.5 Sonnet for synthesis and drafting (better reasoning, fewer hallucinations on technical specs). Local Llama 3.1 70B via Ollama for the QA agent's rule-checking—zero API cost, runs in 400ms on my VPS.

**Source Access:** Firecrawl for web crawling (handles JS-rendered sites, $0.002/page). Jina AI Reader for PDF/arXiv extraction. GitHub API + custom GraphQL for repo analysis.

**Version Control:** Every agent output commits to a private Git repo with signed commits. I review diffs, not raw files. Clients get a clean Google Doc export via Pandoc.

**Monitoring:** LangSmith traces for debugging. Custom Grafana dashboard tracking: cost per deliverable, token efficiency, retry rates, human edit distance (Levenshtein between agent draft and final).

---

## The Onboarding Checklist for New Freelancers

If you're starting from zero, don't build the orchestrator first. Do this:

1. **Write your style guide** — 50 rules minimum. Test it by having Claude rewrite your last three pieces. Measure edit distance.
2. **Pick one repeatable deliverable** — Blog posts? API docs? Case studies? Narrow scope.
3. **Build a single linear chain** — Research → Draft → QA. No branching, no loops. Use a simple Python script, not a framework.
4.
