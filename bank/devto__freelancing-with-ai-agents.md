# Freelancing with AI agents

# How I Use AI Agents to Handle 40% of My Freelance Workload Without Losing Clients

Last year I billed 1,200 hours. Roughly 480 of those hours never touched my keyboard.

I'm not talking about Grammarly suggestions or ChatGPT prompts. I mean actual agents—autonomous workflows that take a brief, execute multi-step tasks, and hand me something I can ship with minor edits. The difference between "AI-assisted" and "AI-delegated" changed my utilization rate from 65% to 82% in six months.

Here's the system, the tools, and the one place it still breaks.

---

## The Architecture: Three Agent Types, One Orchestrator

I don't use a single "AI assistant." I run three specialized agents through a central orchestrator (n8n, self-hosted on a $6/month VPS). Each agent has a distinct contract with me: input format, success criteria, and escalation trigger.

### Agent 1: Research & Brief Synthesis
**Trigger:** New project intake form submitted via Typeform  
**Tools:** Firecrawl for site scraping, Perplexity API for citations, local Llama 3.1 70B for synthesis  
**Output:** Structured brief in Notion—competitor positioning, audience pain points, technical constraints, recommended approach  
**Escalation:** If confidence score < 0.72 on any section, it flags me in Slack with the specific gap

This agent saves me 2–3 hours per project on discovery. The key was training it on my last 50 project briefs so it learns what *I* consider relevant—not what a generic LLM thinks matters.

### Agent 2: First-Draft Production
**Trigger:** Brief marked "Ready for Draft" in Notion  
**Tools:** Claude 3.5 Sonnet via API (long-context), custom prompt library per deliverable type (case study, white paper, technical blog, email sequence)  
**Output:** Google Doc with tracked changes off, comment threads for every claim needing verification  
**Escalation:** Auto-creates Linear ticket for me if hallucination detector (custom regex + embedding similarity check) flags >3 unsourced claims

I wrote the prompt library by reverse-engineering my own best work. Each prompt includes: voice samples, forbidden phrases, structure templates, and 3–5 few-shot examples. The agent produces ~80% of a shippable draft. I spend 45 minutes editing versus 3–4 hours writing.

### Agent 3: QA & Delivery Prep
**Trigger:** I move doc to "Review" folder in Google Drive  
**Tools:** Custom Python script + LanguageTool API + brand guideline checker (vector search against client style guides)  
**Output:** Annotated PDF with: readability scores, brand voice deviations, fact-check flags, formatting issues  
**Escalation:** None—this is pure prep. I review the PDF, accept/reject, ship.

Catches the "their/there" errors I miss at 11 PM. Also catches when I accidentally write "leverage" three times in one paragraph.

---

## The Numbers That Matter

| Metric | Before Agents | After Agents |
|--------|---------------|--------------|
| Avg. hours/project (2,000-word article) | 4.2 | 1.8 |
| Revision rounds/client | 2.3 | 1.1 |
| Time-to-first-draft | 3–4 hours | 22 minutes |
| Monthly admin overhead (invoicing, scheduling, follow-ups) | 12 hrs | 3 hrs |
| **Effective hourly rate** | **$142** | **$218** |

The rate jump isn't magic. It's math: same billable hours, fewer non-billable hours. Clients don't pay for my research process. They pay for the output.

---

## The Stack (Specific Versions, Real Costs)

- **Orchestrator:** n8n 1.28.0 (self-hosted, Hetzner CX22, €4.51/mo)
- **LLM APIs:** Anthropic Claude 3.5 Sonnet (~$180/mo at my volume), Perplexity Pro ($20/mo), local Llama 3.1 70B via Ollama (free after hardware)
- **Scraping:** Firecrawl Cloud ($49/mo) — tried self-hosting, maintenance wasn't worth $49
- **Storage/DB:** Supabase (free tier covers my volume)
- **Monitoring:** Uptime Kuma + custom Slack webhooks for agent failures
- **Version control:** All prompts, workflows, and configs in private GitHub repo with semantic versioning

Total monthly tool cost: ~$267. Pays for itself in the first billable hour.

---

## The Honest Limitation

**Agents cannot sell.**

They can't read a prospect's hesitation on a discovery call. They can't reframe a project when the client describes symptoms instead of root causes. They can't negotiate scope creep with empathy. They can't say "this budget won't get you that outcome, here's what will" without sounding like a contract clause.

I tried building a "proposal agent" that ingests call transcripts and outputs scoped proposals. It produced technically accurate documents that converted at 12% versus my 34%. The missing piece wasn't information—it was judgment. The client needs to feel understood, not processed.

So I still take every discovery call. I still write every proposal. I still manage every relationship. The agents start *after* the contract is signed.

---

## What Breaks (And How I Fixed It)

**Problem:** Agent 2 hallucinated a statistic in a cybersecurity white paper. Client caught it in review.  
**Fix:** Added the hallucination detector (embedding similarity against trusted source corpus) + mandatory citation format in prompt. Now flags at draft stage.

**Problem:** Agent 1 scraped a competitor's staging site with placeholder content. Brief included fake features.  
**Fix:** Added robots.txt + sitemap validation step. Only indexes pages with >200 words and <10% lorem ipsum density.

**Problem:** n8n workflow timed out on a 50-page site scrape.  
**Fix:** Chunked scraping into parallel sub-workflows with Redis queue. Added timeout alerts to Slack.

**Problem:** Local Llama drifted in output quality after Ollama update.  
**Fix:** Pinned model version in docker-compose. Added nightly regression test against golden-set prompts.

---

## Starting Without the Complexity

You don't need n8n, self-hosted LLMs, or custom detectors to begin. Start here:

1. **Pick one repeatable deliverable** you've done 10+ times (e.g., "SaaS
