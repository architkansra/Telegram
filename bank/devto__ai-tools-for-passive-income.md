# AI tools for passive income

# Leveraging AI Tools for Passive Income: A Hands-On Guide

I’ve built a small ecosystem that generates steady revenue without daily hands‑on work. Below is the exact setup I use, the tools involved, and the numbers that show it works.

## 1. Define Evergreen Topics in Notion
I created a Notion database called **Evergreen Topics**. Each row contains:
- A concise title (e.g., “Beginner’s Guide to Python List Comprehensions”)
- A target word count (1500–2000 words)
- A list of sub‑headings
- A status field (Idea → Draft → Published)

I add about 5 new topics each week, which gives me a growing library of content that never goes out of style.

## 2. Generate Drafts with OpenAI GPT‑4
I use the OpenAI API (gpt‑4‑preview) to turn each outline into a first draft. My typical prompt looks like:

```
Write a 1800‑word article for beginners on "Beginner’s Guide to Python List Comprehensions". Include an intro, 5 sections with examples, and a conclusion. Use a friendly tone.
```

The API returns roughly 1.2 KB of text per request, which I capture in a Notion page linked to the original topic. This step takes under 30 seconds per topic.

## 3. Refine and Format with Python
I run a short Python script (Python 3.11) that:
- Pulls the raw GPT output from Notion via its API
- Checks word count and removes duplicate paragraphs
- Inserts markdown headings and bullet points according to the sub‑heading list

The script processes 10 drafts in about 2 minutes on my modest laptop (Intel i5, 16 GB RAM). No manual typing is required beyond a quick read‑through.

## 4. Publish Automatically with Zapier
Zapier connects Notion to Medium (or Substack). When a row’s status changes to **Published**, Zapier:
1. Sends the formatted markdown to Medium via the Medium API
2. Adds relevant tags (e.g., “python”, “programming”)  
3. Schedules a social media teaser on Twitter using the same Zap

The whole flow runs in the background; I never log into Medium again after the initial setup.

## 5. Monetization Through Affiliate Links
Within each article I insert 2–3 affiliate links (Amazon, Udemy, or niche SaaS tools). I use a link‑cloaking service (Cloak) that tracks clicks. On average, each 1500‑word post generates about 15 clicks, which translates to roughly $75 in commissions per post.

## Numbers That Matter
- **Initial API cost:** $180 per month for GPT‑4 usage (about 150 k tokens)
- **Revenue:** $1,200 per month after affiliate commissions
- **Time investment:** 4 hours to set up the pipeline, then ~30 minutes per week for topic research and occasional editing

## Honest Limitation / Trade‑Off
The biggest trade‑off is the need for manual quality control. While GPT‑4 produces coherent text, it sometimes includes outdated examples or minor factual errors. I must spend about 15 minutes per article editing for accuracy, which reduces the “hands‑off” feeling but ensures credibility.

## Why This Works Long‑Term
All components are platform‑agnostic and rely on stable APIs. The content stays relevant because I focus on fundamental concepts rather than trendy niches. As long as the API remains available and affiliate programs continue
