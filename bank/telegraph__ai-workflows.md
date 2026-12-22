# AI workflows

# How I Built an AI Workflow That Actually Saves Me 12 Hours a Week

I spent six months stitching together tools that promised to "revolutionize my productivity." Most created more work than they solved. The system I settled on isn't flashy, but it handles the repetitive cognitive load that used to eat my mornings.

## The Core Stack

**Primary reasoning:** Claude 3.5 Sonnet via API. I pay $20/month for the Pro plan but route heavy lifting through the API at roughly $0.003 per 1K tokens. For the volume I push — about 400K tokens monthly — that's $1.20. The Pro subscription covers the interface; the API handles batch processing.

**Orchestration:** n8n self-hosted on a $6/month DigitalOcean droplet. I tried Zapier and Make. Zapier's pricing scales brutally once you pass 20K tasks/month. Make is cheaper but the error handling drove me crazy. n8n's self-hosted model means I pay infrastructure costs only, and I can debug failed runs in the actual execution logs.

**Knowledge retrieval:** Obsidian vault synced via Syncthing to the droplet, indexed with a local embedding model (bge-small-en-v1.5, 33M parameters, runs on CPU). No Pinecone, no Weaviate, no vector DB bills. The index rebuilds nightly via cron. Query latency averages 200ms.

**Output destinations:** Notion for client-facing deliverables, Google Docs for contracts, markdown files in the vault for everything else.

## The Actual Workflows

### 1. Inbox Triage (Saves ~4 hours/week)

Every email hitting my custom domain routes through a Cloudflare Email Worker → n8n webhook. The workflow:

1. Strips HTML, threading cruft, signatures
2. Classifies: `action_required` / `reference` / `noise` / `spam` using a few-shot prompt with 12 labeled examples
3. `action_required` items get drafted replies in my voice — trained on 200 past sent emails — saved as Gmail drafts
4. `reference` items get summarized to one paragraph, tagged, appended to the relevant project note in Obsidian
5. `noise` gets labeled and archived

False positive rate on `action_required`: ~3%. I review drafts before sending. The classification prompt is 340 tokens; the reply drafting prompt is 680 tokens. Total cost per email: ~$0.0008.

### 2. Meeting Notes to Action Items (Saves ~3 hours/week)

Otter.ai webhook → n8n → Claude → Notion.

1. Transcript arrives, speaker labels normalized
2. Prompt extracts: decisions made, owners, deadlines, blockers, open questions
3. Each action item becomes a Notion task with project tag, assignee, due date
4. Summary appended to the project page
5. Original transcript saved to vault for reference

The prompt includes a "style guide" block: my client's terminology, our project codenames, how we format dates. Without it, the model hallucinates project names. With it, accuracy hits ~94% on action item extraction.

### 3. Research Synthesis (Saves ~3 hours/week)

I dump PDFs, URLs, raw notes into a `/research-inbox` folder in the vault. Nightly workflow:

1. New files detected via file watcher
2. Text extracted (pdfplumber for PDFs, trafilatura for URLs)
3. Chunked at 800 tokens with 100-token overlap
4. Embedded and added to local index
5. Synthesis prompt runs: "Given the new material and existing vault context, update the project brief. Flag contradictions. Note gaps."

Output lands in the project brief note with a `🔄 updated` timestamp. I review weekly. The synthesis prompt is the most expensive single call — ~2,200 tokens — but runs once nightly per active project (usually 3-4).

### 4. Content Repurposing (Saves ~2 hours/week)

Long-form piece (newsletter, case study, proposal) → n8n → multiple output formats:

- LinkedIn post (1300 chars, hook-first)
- Twitter thread (8-12 tweets)
- Email newsletter segment (300 words, one CTA)
- Three bullet points for team standup

Each format has its own prompt with platform-specific constraints. The LinkedIn prompt enforces: line break every 1-2 sentences, one external link max, ends with question. The thread prompt enforces: tweet 1 hooks, tweet N concludes with CTA, each tweet < 280 chars including numbers.

## The Glue: Prompt Versioning

Every prompt lives in the vault as a markdown file with frontmatter:

```yaml
---
version: 3.2
last_tested: 2024-11-15
tokens_estimate: 680
cost_estimate_usd: 0.002
regression_notes: "v3.1 over-apologized in replies; v3.2 fixed with 'direct but warm' instruction"
---
```

n8n reads the file at runtime. When I tweak a prompt, I bump the version, run 20 test cases through a manual "evaluate" workflow that compares outputs against golden examples. If regression score drops below 90%, I don't deploy.

This took me three weekends to build. It prevents the silent degradation that happens when you "just adjust the prompt a little."

## Numbers That Matter

| Metric | Value |
|--------|-------|
| Monthly API spend | $1.20 |
| Infrastructure (droplet + domain + Cloudflare) | $8/month |
| Time saved (measured via Toggl, 8-week avg) | 11.7 hours/week |
| Setup time (initial build + prompt engineering) | ~40 hours |
| Break-even | Week 4 |
| False positive rate (inbox triage) | 3% |
| Action item extraction accuracy | 94% |
| Prompt regression catch rate | 100% (since implementing versioning) |

## The Honest Limitation

**This system breaks when context exceeds the vault's knowledge boundary.**

If a client introduces a new project with novel terminology, the research synthesis hallucinates connections to old projects. The inbox triage misclassifies emails referencing the new work. The meeting extractor invents action items that sound plausible but don't exist.

I solve this by manually seeding the vault with a "project charter" — 500-800 words of ground truth: name, key people, terminology, success criteria, known risks — before any automated workflow touches it. Without that seed, the first two weeks of a new project require heavy manual correction.

The automation doesn't eliminate judgment. It moves judgment upstream: from "process this email" to "define the rules once, then audit
