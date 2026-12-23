# AI workflows

# How I Built AI Workflows That Actually Save Me Time

I spent six months trying to automate my content pipeline with AI. The first three months produced garbage—generic blog posts, hallucinated facts, and formatting that broke every time I touched it. The breakthrough wasn't a better prompt. It was stopping to treat AI like a magic box and starting to treat it like a junior employee who needs clear SOPs.

Here's the system that now handles 80% of my first-draft work.

## The Architecture: Three Layers, Not One Prompt

Most people write one massive prompt and wonder why it fails. I split every workflow into three distinct layers:

**Layer 1: Context Pack** — A markdown file the model reads before every task. Mine includes: brand voice guidelines (200 words), audience profile (150 words), forbidden phrases list (47 items), and 5–10 few-shot examples of good vs. bad output. This file lives in my project root and gets version-controlled like code.

**Layer 2: Atomic Tasks** — Each step does exactly one thing. "Research stats on email open rates" is one task. "Draft intro paragraph" is another. "Add H2s every 300 words" is a third. I chain them with a simple Python script that passes output from step N to step N+1. Total script: 84 lines including error handling.

**Layer 3: Quality Gates** — Automated checks between steps. Word count thresholds. Forbidden phrase detection. Citation format validation. If a gate fails, the workflow stops and flags the specific step. I review failures once a week; they've dropped from 40% to under 3%.

## A Concrete Example: Newsletter Production

Every Tuesday I run this pipeline for my 12,000-subscriber list:

1. **Ingest** — RSS feeds from 14 sources feed into a SQLite DB. A scheduled job runs at 6 AM, pulls last 7 days, deduplicates by title similarity (Levenshtein distance > 0.85).
2. **Score** — Each item gets scored 1–10 on relevance using a fine-tuned classifier I trained on 2,000 manually labeled examples. Threshold: ≥7 moves forward.
3. **Summarize** — Top 5 items get 60-word summaries via GPT-4o with temperature 0.3. Prompt includes: "Write like you're telling a smart friend what matters. No marketing speak."
4. **Assemble** — Jinja2 template builds the HTML. Adds subject line (A/B tested variants), preheader, footer with unsubscribe link.
5. **Review** — Sends test email to me. I spend 8 minutes scanning, tweaking 2–3 sentences, hitting send.

Total hands-on time: 12 minutes. Before this workflow: 90 minutes.

## Tools That Earned Their Keep

- **LangChain** — Only for the orchestration layer. I ripped out their prompt templates and use raw f-strings. Less abstraction, fewer surprises.
- **Pydantic** — Every task output validates against a schema. Catches missing fields before they cascade.
- **SQLite + pandas** — Zero-config storage for the content DB. Handles my volume (500 items/week) without a server.
- **GitHub Actions** — Runs the pipeline on schedule. Logs to a private repo. Free tier covers it.
- **PromptLayer** — Logs every prompt/response pair with metadata. Essential for debugging why step 3 suddenly started outputting bullet points instead of paragraphs.

## The Honest Trade-off

This system is brittle when the underlying model changes. When GPT-4o dropped, my summarization step started adding em dashes everywhere—my few-shot examples used them, but the new model over-indexed. Took me two days to retrain the classifier and adjust the few-shots. If you can't afford 48 hours of downtime every 6–12 months, keep a human fallback ready.

## What I'd Build Next

If I started over, I'd invest earlier in evaluation harnesses. I have unit tests for code but relied on "vibes" for AI output quality for too long. Now I'm building a test set of 100 representative inputs with gold-standard outputs, scored by an LLM judge (calibrated against my own ratings). Aiming for 95% agreement before I consider a workflow "done."

The workflows aren't magic. They're just software engineering applied to prompt chains. Version control your prompts. Test your outputs. Monitor your failure rates. The AI part is the easiest component to swap.
