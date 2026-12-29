# Freelancing with AI agents

# I Run a Freelance Business With AI Agents: Here's the Stack

My freelance business runs on three AI agents and a $40/month tool budget. I sell outcomes, not hours, and the agents do the repetitive middle work while I do the judgment work. This is the exact setup, the services I sell, and the one trade-off that keeps biting me.

## What "agent" means in my context

Not a chatbot. An agent is a loop: it gets a goal, picks a tool, observes the result, and decides the next step without me clicking through every screen. I have three of them.

- **Research agent** — built on Claude with browser tooling. Takes an ICP description and returns a deduped lead list with company size, tech stack, and a one-line personalization hook.
- **Content agent** — takes a keyword and a brief, pulls top-ranking pages, extracts headings, and drafts an outline plus a first draft in my voice.
- **Ops agent** — a n8n workflow that triages inbound email, drafts replies, and logs leads into a Notion database.

Each one is ugly. None of them are products I'd sell. They're internal machinery.

## The stack and what it costs

| Tool | Monthly cost | Job |
|---|---|---|
| Claude API (Sonnet) | ~$22 | Brain for all three agents |
| n8n (self-hosted on a $5 VPS) | $5 | Ops agent orchestration |
| Firecrawl | $16 | Clean web scraping for research agent |
| Notion | $0 (free tier) | Client-facing deliverables |
| Resend | $0 (free tier) | Email sending from ops agent |

Total: roughly $43. I invoice in USD and the margin on a single $150 deliverable covers the whole month.

## The service I sell most: lead lists

This is the clearest example of agent-as-freelance-product.

**Input from client:** "I sell SOC 2 compliance software to fintech startups with 50–200 employees in the US."

**What I deliver:** a CSV of 200 companies with name, domain, employee count, LinkedIn company page, primary contact name + title, email (verified), and one personalization line.

**How the agent does it:**

1. I paste the ICP into a prompt template. The research agent queries LinkedIn via a scraper, filters by employee count and industry tags, and returns raw company URLs.
2. For each company, the agent fetches the homepage and `/careers` page through Firecrawl. It extracts tech stack hints (job postings mentioning AWS, SOC 2, etc.) and recent funding or news from the homepage footer.
3. The agent scores each company 1–5 on fit using a rubric I wrote. Anything below 3 gets dropped.
4. For the surviving companies, it searches for a VP of Engineering or Head of Security, finds their email through a verifier API, and writes a one-line personalization hook referencing a specific detail from step 2.
5. Output is a CSV I spot-check by opening 10 random rows.

**Pricing:** $150 for 200 leads, $0.75/lead thereafter. Turnaround: I quote two business days, the agent finishes in about 40 minutes, and I spend 30 minutes on QA.

## The service I sell second: content briefs

Clients give me a target keyword. I deliver a Notion doc with:

- Search intent classification (informational / commercial / transactional)
- Top 10 competing pages with word count, H2 structure, and content gaps
- Recommended outline with H2/H3s
- 5 internal link targets from their existing site
- 3 questions their page must answer to win the snippet
- A 1,200-word first draft in their brand voice (trained on 3 of their published posts)

The content agent does steps 1–5 in about 15 minutes. I write or heavily edit step 6 myself, because first drafts from agents read flat and clients can tell. I charge $200 per brief, $350 if they want the final article polished.

## The ops agent (the one that pays for itself)

The n8n workflow watches a single inbox. When an email arrives:

1. Classify: new lead, existing client, spam, or admin.
2. If new lead: extract company, budget hint, and service requested; create a Notion row; draft a reply that quotes a price range and proposes a 15-minute call; save as draft (never auto-send).
3. If existing client: pull their last 3 deliverables from Notion, draft a status reply.
4. If admin/spam: archive and label.

I review drafts twice a day. The agent never sends anything without me. Auto-send is where freelance relationships die.

## The honest limitation

Here's
