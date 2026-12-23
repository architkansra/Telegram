# AI workflows

# How I Built an AI Workflow That Handles 80% of My Content Research

## The problem I was actually trying to solve

Six months ago I was spending three to four hours every Monday morning just gathering sources for the week's articles. Not writing. Not editing. *Gathering*. RSS feeds, newsletters, Twitter threads, academic papers, competitor blogs—all manually copied into Notion, tagged, and summarized.

The breaking point wasn't the time. It was the inconsistency. Some weeks I'd catch everything important. Other weeks I'd miss a major study because it was buried in a substack I hadn't checked yet.

## The workflow that replaced it

```
RSS/Newsletter sources → n8n → GPT-4o-mini (summarize + tag) → Notion database → Daily digest email
```

That's the whole thing. Here's what each piece actually does:

**n8n** (self-hosted on a $6/month Hetzner VPS) pulls from 47 RSS feeds and 12 newsletter forwards via a dedicated Gmail address. Runs every four hours. Cost: basically zero after the VPS.

**GPT-4o-mini** processes each new item with a structured prompt: extract the core claim, identify the evidence type (study, anecdote, data release, opinion), assign 1-3 topic tags from my controlled vocabulary, and write a two-sentence summary. Temperature 0.3. Cost: roughly $0.00015 per item, so about $2.30/month at current volume.

**Notion database** receives the structured output via API. Properties: Source, URL, Core Claim, Evidence Type, Tags, Summary, Date Added, Status (Unread/Queued/Used/Archived). I built a filtered view that shows only Unread items tagged with my active topics.

**Daily digest** is a simple Notion-to-email script (also n8n) that sends me 15-20 items every morning at 7am, grouped by tag, with one-click "Mark Queued" buttons that update the database via webhook.

## The numbers that matter

- **Setup time**: ~6 hours over two weekends (including learning n8n's expression syntax)
- **Ongoing maintenance**: 15 minutes/week adjusting feed list or prompt tweaks
- **Items processed**: 340-420 per week
- **False positive rate**: ~8% (items tagged relevant that aren't actually useful)
- **Miss rate**: ~3% (spot-checked against manual review of sources)
- **Time saved**: 2.5-3.5 hours/week consistently

## The prompt that does the heavy lifting

```
You are a research analyst for a technology writer. Analyze the following article/content and output ONLY valid JSON with these fields:
- core_claim: one sentence, the central argument or finding
- evidence_type: one of [peer_reviewed_study, preprint, industry_report, company_announcement, expert_analysis, data_release, opinion_editorial, case_study, other]
- tags: array of 1-3 from this exact list: [ai_agents, llm_eval, rag, fine_tuning, prompting, ai_economics, ai_regulation, hardware, open_source, benchmarks, ai_safety, coding_agents, voice_video, other]
- summary: two sentences max, plain language, no hype words (breakthrough, revolutionary, game-changer, etc.)
- relevance_score: 1-10 integer, how likely this is useful for technical deep-dives

Title: {{ $json.title }}
Content: {{ $json.contentSnippet }}
Source: {{ $json.feedTitle }}
```

The `relevance_score` field lets me filter the digest view to only show items scoring 6+. That single field cut my morning review from 25 minutes to 8.

## Where it fails

The system cannot evaluate *credibility* of the source itself. It treats a rigorous benchmarking study from Epoch AI the same as a vendor blog post claiming "99% accuracy" with no methodology. I still have to apply judgment. The workflow surfaces candidates; it doesn't vet them.

Also: paywalled content. The RSS feeds only give abstracts. For full-text analysis I'd need to integrate a browser automation layer (Playwright + 2Captcha for paywalls), which introduces fragility and cost I haven't justified yet.

## What I'd build next if I had the time

A second-stage prompt that takes the top 5 items per tag each week and writes a "landscape brief"—synthesizing agreements, contradictions, and gaps across sources. Basically automating the synthesis step I currently do manually on Sunday nights.

But the current system pays for itself in time saved every single week. That's the threshold I needed to clear.
