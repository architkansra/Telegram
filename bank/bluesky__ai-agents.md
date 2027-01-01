# AI agents

# The AI Agent That Finally Saved Me 4 Hours a Week (And the One That Didn't)

I've tested six agent frameworks over the past year. Most are demoware. Two actually pay for themselves.

## What Worked: Browser-Use + Local LLM

**Setup cost:** $0 (runs on my M2 MacBook Air, 16GB RAM)
**Time to first working agent:** 45 minutes
**Weekly time saved:** ~4 hours on repetitive research tasks

The stack:
- **Browser-Use** (open source, Python) — drives Chrome via CDP, handles login flows, pagination, infinite scroll
- **Ollama** running **Qwen2.5-Coder-14B** — local inference, no API costs, no data leaves machine
- **SQLite** for state persistence — survives crashes, lets me resume multi-step jobs

**Concrete example:** Every Monday I need competitor pricing from 12 SaaS sites. Some require login, some have dynamic tables, one uses a weird React grid. Wrote one agent that:
1. Reads credentials from 1Password CLI (`op read op://Private/CompetitorPortal/password`)
2. Logs in, handles 2FA via TOTP secret stored in 1Password
3. Navigates to pricing page, waits for hydration, extracts table rows
4. Normalizes to CSV: `competitor, plan, monthly_price, seats_included, last_checked`
5. Commits to git repo with timestamped commit message

Runs via `launchd` every Monday 6 AM. I review the diff over coffee. Catches price changes before sales team hears about them.

## What Failed: CrewAI + GPT-4o

**Cost:** ~$180 in API calls over 3 weeks
**Time invested:** 12 hours debugging
**Result:** Abandoned

The promise: "agents that collaborate." The reality: fragile prompt chains. My "research crew" (planner → searcher → synthesizer → fact-checker) hallucinated sources 30% of the time. Adding a "critic" agent just added latency. The framework encourages over-engineering — I spent more time tuning system prompts than the actual task warranted.

**Honest trade-off:** Local models (Qwen, CodeLlama, DeepSeek-Coder) handle structured extraction *better* than GPT-4o for DOM-heavy tasks because they're trained on HTML/JSON. But they fail at open-ended reasoning. Don't ask a local 14B model to "figure out the best strategy." Give it a rigid schema and a DOM snapshot.

## The Pattern That Actually Scales

```
deterministic code (navigation, auth, pagination)
        ↓
local LLM (extraction, classification, normalization)
        ↓
deterministic code (validation, storage, alerting)
```

LLM only touches the messy middle. Everything before and after is boring Python with tests.

## One Limitation I Haven't Solved

Sites that rotate DOM structure weekly (looking at you, Salesforce Lightning). My agent breaks, I fix the selector, it works for 3 weeks, repeat. No framework solves this — it's a maintenance tax. I budget 30 min/month per critical agent for selector rot.

---

**If you try one thing:** Install Browser-Use (`pip install browser-use`), point it at a site you scrape manually today, and extract *one* table to JSON. Don't build a framework. Solve one extraction.---
*Published as part of the automated evergreen content system. This post contains no time-sensitive references and is designed to remain relevant indefinitely.*
