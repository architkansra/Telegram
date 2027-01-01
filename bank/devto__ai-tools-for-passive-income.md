# AI tools for passive income

# How I Built a $400/Month Passive Income Stack With AI Tools (And Where It Breaks)

I didn't set out to build a passive income empire. I set out to stop doing the same copy-paste tasks every week.

Six months in, the stack runs mostly unattended. It pays for my cloud bills, a few nice dinners, and the occasional hardware upgrade. Here's exactly what I built, what it costs, and where it still needs me.

## The Stack Overview

| Component | Tool | Monthly Cost | Time to Set Up | Monthly Maintenance |
|-----------|------|--------------|----------------|---------------------|
| Content generation | Claude API + custom prompts | $45 | 2 weeks | 2 hours |
| Image generation | Midjourney + Stable Diffusion local | $30 | 3 days | 30 min |
| Publishing | Custom Python + Ghost CMS | $12 | 1 week | 1 hour |
| Distribution | Buffer API + custom scheduler | $15 | 2 days | 45 min |
| Analytics | Plausible + custom dashboard | $9 | 1 day | 15 min |
| **Total** | | **$111** | **~4 weeks** | **~4.5 hours** |

Revenue: $400-520/month from affiliate commissions (hosting, dev tools, courses) and a single digital product.

Net: ~$300-400/month after costs.

---

## Component 1: Content Generation That Doesn't Sound Like AI

The breakthrough wasn't better prompts. It was building a **content pipeline** instead of a prompt library.

### My Pipeline Architecture

```
Topic → Research Agent → Outline Generator → Section Writer → Editor Agent → Human Review → Publish
```

Each stage is a separate Claude call with a specific system prompt. The research agent pulls from my curated source list (50+ dev blogs, documentation sites, GitHub trending). The outline generator enforces my structure: problem → context → solution → code → caveats → next steps.

### The Prompt That Changed Everything

My section writer prompt includes this constraint:

> "Write as a senior developer explaining to a mid-level colleague. Include one specific error message you've seen, one performance number you've measured, and one opinion you hold that reasonable people disagree with. No introductory fluff. No 'in today's world.'"

This single constraint eliminated 80% of the "AI voice" tells.

### Numbers That Matter

- **Average article**: 2,200 words, 4 code blocks, 3 external links
- **Claude API cost per article**: $0.18-0.35 depending on research depth
- **Human edit time**: 15-25 minutes (down from 3-4 hours writing from scratch)
- **Rejection rate**: ~15% of generated drafts get scrapped entirely

### The Limitation

The pipeline cannot generate **genuine discovery content**—the "I spent three days debugging this race condition and here's what I found" posts. Those still come from me. The pipeline handles explanation, synthesis, and tutorial content well. It fails at original debugging narratives.

---

## Component 2: Images That Don't Look Like Midjourney

Stock photos kill credibility. Generic AI art screams "low effort." I use a hybrid approach:

### For Technical Diagrams: Mermaid + Custom CSS

```mermaid
graph TD
    A[User Request] --> B{Auth Valid?}
    B -->|No| C[401 Response]
    B -->|Yes| D[Rate Limit Check]
    D -->|Exceeded| E[429 Response]
    D -->|OK| F[Process Request]
```

Rendered via Mermaid CLI with a custom theme matching my site's colors. Cost: $0. Time: 5 minutes per diagram.

### For Conceptual Illustrations: Stable Diffusion Local (SDXL + ControlNet)

I run an A10G instance on RunPod ($0.34/hour) with these fixed settings:
- **Model**: SDXL base + custom LoRA trained on 200 hand-picked technical illustrations
- **ControlNet**: Canny edge detection from rough sketches I draw in Excalidraw
- **Resolution**: 1024x1024 → ESRGAN 4x upscale
- **Batch**: 4 images per prompt, pick best

### For Hero Images: Midjourney v6 with --style raw

Prompt template:
```
[concept] --style raw --stylize 50 --ar 16:9 --v 6
```

The `--style raw --stylize 50` combination strips the "Midjourney aesthetic." I generate 12, keep 1.

### Cost Breakdown

| Method | Cost/Image | Time | Use Case |
|--------|------------|------|----------|
| Mermaid | $0 | 5 min | Architecture, flow, data models |
| SDXL Local | $0.12 | 8 min | Conceptual, metaphors, UI mockups |
| Midjourney | $0.25 | 3 min | Hero images, social cards |

---

## Component 3: Publishing Without Touching a CMS

I built a **Git-based publishing pipeline**. Articles live as markdown in a private repo. A GitHub Action handles the rest.

### The Workflow

```yaml
# .github/workflows/publish.yml
on:
  push:
    branches: [main]
    paths: ['articles/*.md']

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Validate frontmatter
        run: python scripts/validate_frontmatter.py
      - name: Optimize images
        run: python scripts/optimize_images.py
      - name: Deploy to Ghost
        run: python scripts/deploy_to_ghost.py
        env:
          GHOST_ADMIN_KEY: ${{ secrets.GHOST_ADMIN_KEY }}
      - name: Queue social posts
        run: python scripts/queue_social.py
        env:
          BUFFER_TOKEN: ${{ secrets.BUFFER_TOKEN }}
```

### Frontmatter Schema (Enforced by Validation Script)

```yaml
---
title: "Exact title for SEO and social"
slug: "kebab-case-url-slug"
description: "160 chars max, appears in search/social"
tags: ["tag1", "tag2"]  # max 5, from controlled vocabulary
canonical_url: ""  # optional, for cross-posts
published_at: ""  # empty = draft, ISO string = scheduled
featured_image: "path/to/image.webp"
reading_time_minutes: 8  # auto-calculated if missing
affiliate_links:  # tracked separately
  - url: "https://..."
    label: "Hosting I use"
    program: "digitalocean"
---
```

### Why Ghost?

- **API-first**: Everything scriptable
- **Native memberships**: If I ever want paid tiers
- **No PHP**: My stack is Python/TypeScript
- **Cost
