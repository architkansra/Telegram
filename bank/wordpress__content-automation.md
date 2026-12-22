# Content automation

# Building a Scalable Content‑Automation Pipeline That Actually Works

I’ve spent the last few years stitching together a handful of off‑the‑shelf tools into a repeatable system that turns raw ideas into published posts without me touching a keyboard for every single article. Below is the exact workflow I use, the tools that make it possible, the numbers that keep it predictable, and the one trade‑off I still wrestle with.

## 1. The High‑Level Flow

1. **Idea capture** – a single Notion database where every topic lives as a row.  
2. **Research & outline** – a Make (formerly Integromat) scenario that pulls the top 5 SERP results for the target keyword, extracts headings, and writes a structured outline into the same Notion row.  
3. **Draft generation** – an OpenAI‑powered step (GPT‑4‑turbo) that receives the outline and returns a 1,200‑word draft in Markdown.  
4. **Human polish** – I review the draft, add proprietary data, and push the final Markdown to a “Ready‑to‑Publish” view.  
5. **Publish & syndicate** – a Zapier zap watches the “Ready‑to‑Publish” view, creates a new WordPress post, adds featured image from Unsplash (via API), and pushes the same content to Medium and LinkedIn via their respective APIs.

All five steps run automatically once a day; I only intervene at step 4.

## 2. Tool Stack & Why I Chose Each

| Step | Tool | Reason |
|------|------|--------|
| Idea capture | **Notion** (free plan) | Flexible database, kanban view, easy API access |
| Research | **Make** + **SerpApi** | Handles pagination, returns clean JSON, 1,000 free calls/month |
| Drafting | **OpenAI API (GPT‑4‑turbo)** | 4 k token context, low latency, cost ≈ $0.02 per 1 k tokens |
| Polish & approval | **Notion** (same DB) | Keeps everything in one place, version history |
| Publish | **Zapier** (Starter plan) + **WordPress REST API**, **Medium API**, **LinkedIn UGC API** | No‑code multi‑platform posting, 750 tasks/month included |
| Images | **Unsplash Source API** | Royalty‑free, searchable by keyword, no attribution required for commercial use |

## 3. Concrete Numbers That Keep the Pipeline Predictable

| Metric | Value |
|--------|-------|
| Ideas added per week | 12‑15 |
| Automated research calls per idea | 1 (SerpApi) |
| Tokens consumed per draft | ~2,200 (≈ $0.04) |
| Average draft length | 1,200 words |
| Human edit time per article | 12‑18 minutes |
| Published articles per month | 30‑35 |
| Total monthly API cost (OpenAI + SerpApi) | ≈ $12 |
| Zapier tasks used per month | ~350 (well under the 750‑task limit) |

These figures have been stable for six months; the only variable is the number of ideas I feed the system.

## 4. Step‑by‑Step Implementation Details

### 4.1 Notion Database Schema
| Property | Type | Example |
|----------|------|---------|
| Title | Title | “How to Reduce Churn in SaaS” |
| Keyword | Text | “saas churn reduction” |
| Status | Select | Idea → Research → Draft → Review → Ready |
| Outline | Long text | (auto‑filled) |
| Draft | Long text | (auto‑filled) |
| Final Markdown | Long text | (manual) |
| Publish Date | Date | (optional, for scheduling) |

### 4.2 Make Scenario – Research & Outline
1. **Trigger** – “Watch Notion rows” where Status = *Research*.  
2. **SerpApi Search** – `q={{Keyword}}&num=5`.  
3. **Iterator** – Loop through each organic result.  
4. **HTTP Request** – Fetch the page HTML (timeout 8 s).  
5. **HTML → Text** – Strip tags, keep headings (`h1`‑`h3`).  
6. **Aggregate** – Concatenate headings into a bullet list.  
7. **Update Notion** – Write the list into *Outline*, set Status = *Draft*.

### 4.3 Make Scenario – Draft Generation
1. **Trigger** – “Watch Notion rows” where Status = *Draft*.  
2. **OpenAI Completion** – Prompt:  

```
You are an expert SEO copywriter. Using the outline below, write a 1,200‑word article in Markdown.
Include H2/H3 headings, bullet points, and a concise conclusion.
Outline:
{{Outline}}
```  

3. **Parse Response** – Store raw Markdown in *Draft*, set Status = *Review*.

### 4.4 Human Review (Manual)
- Open the Notion row, read the draft, insert proprietary metrics, case‑study snippets, or internal links.  
- Paste the polished version into *Final Markdown* and change Status = *Ready*.

### 4.5 Zapier Zap – Publish & Syndicate
1. **Trigger** – New Notion row with Status = *Ready*.  
2. **WordPress Action** – Create post:  
   - Title = *Title*  
   - Content = *Final Markdown* (converted via “Markdown to HTML” formatter)  
   - Featured Image = Unsplash search `{{Keyword}}` (randomized).  
3. **Medium Action** – Create story (same HTML).  
4. **LinkedIn Action** – Create UGC post with link to WordPress URL.  
5. **Update Notion** – Set Status = *Published*, store each platform URL.

All actions run sequentially; a single Zap consumes ~10 tasks per article.

## 5. The One Honest Limitation

**Quality control still needs a human eye.**
