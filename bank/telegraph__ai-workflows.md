# AI workflows

# How I Built AI Workflows That Actually Save Time Instead of Creating More Work

I spent six months stitching together language models, APIs, and automation tools before I realized I was solving the wrong problem. The breakthrough wasn't better prompts or fancier models—it was treating AI like a junior employee who needs clear handoffs, not a magic box.

Here's the system that stuck.

## The Architecture That Worked

**Three layers, each with a single job:**

1. **Capture** — Get information into a structured format without me typing
2. **Process** — Transform that structure using the right model for the task
3. **Deliver** — Put the output exactly where it needs to go, formatted correctly

Any workflow that tries to do two of these in one step becomes brittle. I learned this after rebuilding the same content pipeline three times.

## Capture: Stop Copy-Pasting

**Tools that earn their keep:**

- **Obsidian + Templater plugin** for meeting notes — one keyboard shortcut creates a dated note with sections for decisions, action items, and open questions. The template forces structure I'd otherwise skip.
- **Raycast AI commands** for quick captures — `⌘+Space`, type "capture", paste the Slack thread or email, get structured JSON back. Costs about $0.02 per capture using GPT-4o-mini.
- **Zapier webhooks** for form submissions and CRM updates — not glamorous, but they've run 2,300+ times without me touching them.

The rule: if I'm copying text between apps manually, the workflow is broken. I fix the pipe, not the bucket.

## Process: Match Model to Task

I used to send everything to the biggest model. Waste of money and latency. Now:

| Task | Model | Why |
|------|-------|-----|
| Classification, extraction, formatting | GPT-4o-mini / Claude 3 Haiku | 10x cheaper, 3x faster, accurate enough |
| Synthesis, strategy, creative direction | GPT-4o / Claude 3.5 Sonnet | Worth the premium for judgment calls |
| Code generation, data analysis | GPT-4o / Claude 3.5 Sonnet | Handles complexity without hallucinating APIs |
| Bulk processing (1000+ items) | Fine-tuned 4o-mini or local Llama 3.1 70B | Predictable cost, no rate limits |

**Concrete example — weekly client report pipeline:**

1. Zapier pulls Jira tickets + GitHub PRs + Notion updates → single JSON
2. Haiku extracts: decisions made, blockers, metrics changed, risks raised
3. Sonnet writes the narrative: "Shipped X, blocked on Y, risk Z increased because..."
4. Templater drops it into Notion with client-specific formatting
5. Raycast command emails the stakeholder summary

Total cost: ~$0.15 per report. Time: 3 minutes of review vs 45 minutes writing.

## Deliver: Format at the End

The mistake everyone makes: asking the model to output "a professional email" or "a Notion page." Models hallucinate formatting. Instead:

- Models output **structured data** (JSON, Markdown, CSV)
- A deterministic step applies formatting — templates, CSS, Notion API calls
- This step is code, not prompts. It doesn't drift.

My Notion delivery script is 80 lines of Python. It handles page creation, property mapping, relation linking, and icon assignment. The LLM never sees it. When Notion changes their API, I fix 80 lines, not 50 prompts.

## The Honest Limitation

**This system fails on ambiguity.**

If a client sends "make the dashboard faster" without context, no workflow saves me. I still need a 15-minute call to clarify: which dashboard, what "faster" means, what trade-offs are acceptable. The automation handles *execution* once the brief is clear. It doesn't replace *discovery*.

I tried building a "clarification agent" that asks follow-up questions. It asked good questions but clients ignored it. Human conversation compresses context faster than any turn-based interface. I accepted this limitation and built a "brief intake" template instead — a Notion form that forces the right fields before the workflow triggers.

## What I'd Build Next

If I started over, I'd invest earlier in **evaluation harnesses**. Not vibe checks — automated tests that run sample inputs through the pipeline and flag regressions. Currently I have 47 test cases across 6 workflows. They've caught 12 silent failures (model behavior shifts, API changes, template breaks) that would have reached clients.

The harness cost two weekends to build. It saves me roughly one "oh no" morning per month.

## The Meta-Workflow

Every Monday, 20 minutes:
1. Review failed runs in the evaluation dashboard
2. Check cost dashboard — flag any workflow >20% over baseline
3. Scan one random output from each workflow for quality
4. Update one prompt or template based on what annoyed me last week

That's it. The system runs. I maintain it. The ratio feels right.
