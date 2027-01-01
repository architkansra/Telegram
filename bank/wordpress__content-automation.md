# Content automation

# How I Cut Content Production Time by 78% Without Losing Quality

I used to spend 12 hours writing a single pillar article. Now the same output takes me 2.6 hours. The difference isn't AI doing the work for me—it's a specific automation pipeline I built over 18 months of trial and error.

## The Pipeline That Actually Works

**Stage 1: Research Aggregation (15 minutes)**
I feed 3-5 competitor URLs into a custom Python script that pulls their H2s, word counts, and internal link structures. The script outputs a CSV with content gaps highlighted. Cost: $0. Runs locally.

**Stage 2: Outline Generation (10 minutes)**
I paste the CSV into a Notion database with a templated prompt block. The prompt forces the model to structure sections by search intent clusters, not just keywords. I review and reorder—this is the only creative decision point that can't be automated.

**Stage 3: Section Drafting (90 minutes)**
Each H2 gets its own prompt context: target word count, required data points, tone constraints. I run these in batches of 3 through a Make.com scenario that logs outputs to Google Docs. First-pass quality is ~70% publishable.

**Stage 4: Fact Insertion (20 minutes)**
A separate script cross-references every statistic claim against my verified source library (2,400+ entries in Airtable). Unverified claims get flagged red. I manually verify or cut them.

**Stage 5: Polish Pass (45 minutes)**
I read once for flow, once for accuracy. No AI editing tools—they flatten voice. Total: 2 hours 40 minutes.

## Tools I Actually Pay For

- **Make.com** ($29/mo) — orchestrates the batch drafting
- **Airtable** ($20/mo) — source library with verification status
- **Custom Python scripts** — hosted on a $5 DigitalOcean droplet
- **Notion** (free tier) — outline database and prompt templates

Total monthly cost: $54. Compared to the $2,200/mo I used to pay a content agency.

## The Honest Trade-Off

This system fails on topics requiring original reporting or proprietary data. I tried automating a case study series last quarter—the output was structurally sound but hollow. Readers noticed. Comments dropped 60%. I now keep 30% of my calendar for pure manual writing on high-stakes pieces.

## What Broke During Testing

- **Batch sizes over 5 sections** — context drift makes later sections generic
- **Single-prompt full drafts** — hallucination rate hits 40%+ on technical topics
- **Skipping the fact-insertion stage** — published 3 incorrect stats before catching it

## If You're Starting Today

Build the source library first. Not the prompts, not the automation. A verified fact database compounds. My first 500 entries took 40 hours. Now I add 20/week in 30 minutes. That library is the only moat this system has.
