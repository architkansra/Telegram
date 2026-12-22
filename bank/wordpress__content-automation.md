# Content automation

# Building a Content Automation System That Actually Publishes

I spent three years manually writing, formatting, and scheduling every piece of content across four websites. The breaking point came when I calculated I was spending 18 hours per week just on the mechanical parts—uploading images, setting meta descriptions, checking internal links, pushing to social. That's 936 hours a year on tasks that don't require my brain.

Here's the system I built to reclaim that time, the specific tools that survived my testing, and the one trade-off I still negotiate with every month.

## The Architecture That Worked

**Core principle:** Separate creation from distribution. My writing happens in one environment, publishing happens in another, and they talk through a structured pipeline.

### Layer 1: Content Production (Where I Actually Write)

I write in Obsidian using a custom template that forces structure before I type a word:

```
---
title: 
target_keyword: 
word_count_target: 
internal_links_required: 3
external_links_required: 2
image_prompts: 
meta_description: 
schema_type: Article
status: draft
---

# {{title}}

## Key Points to Cover
- 
- 
- 

## Internal Links to Include
1. [[post-slug-1]]
2. [[post-slug-2]]
3. [[post-slug-3]]

## Content
```

Every post starts here. The front matter becomes my API payload later. I write 2-3 posts per session, usually 1,800-2,400 words each. The template prevents the "I'll add meta description later" trap that used to leave 40% of my posts without one.

### Layer 2: The Transformation Pipeline

I use a Python script that runs daily via cron on a $6/month DigitalOcean droplet. It does three things:

1. **Scans** my Obsidian vault (synced via Syncthing) for files with `status: ready`
2. **Transforms** markdown to WordPress blocks using `markdown-it` with a custom renderer that handles my specific block patterns—callouts become `wp:group` with a border class, tables become `wp:table` with responsive wrapper
3. **Posts** via WordPress REST API with application passwords, including featured image upload from a local `/assets` folder that matches the post slug

The script is 247 lines including error handling. Key snippet for the block transformation:

```python
def render_callout(tokens, idx, options, env, self):
    token = tokens[idx]
    content = token.content.strip()
    icon_map = {'note': '📝', 'warning': '⚠️', 'tip': '💡'}
    icon = icon_map.get(content.split(':')[0].lower(), '📝')
    return f'<!-- wp:group {{"className":"callout callout-{content.split(":")[0].lower()}"}} --><div class="wp-block-group callout callout-{content.split(":")[0].lower()}"><!-- wp:paragraph --><p><strong>{icon} {content.split(":")[0].title()}</strong> {":".join(content.split(":")[1:]).strip()}</p><!-- /wp:paragraph --></div><!-- /wp:group -->'
```

### Layer 3: Distribution Automation

Once published, a Zapier webhook catches the `publish_post` action and:

- Pushes to Buffer (Twitter, LinkedIn, Threads) with platform-specific copy variations I write in the Obsidian front matter
- Adds the post URL to my Airtable content calendar with published date, word count, and target keyword
- Triggers a webhook to my internal linking script that scans the new post for `[[wiki-links]]` and updates the corresponding posts' "Related Articles" blocks via WordPress API

The internal linking script alone saved me 3 hours per week. It maintains a SQLite database of all posts, their keywords, and existing link counts. When a new post publishes, it finds the 3 most relevant existing posts (by keyword overlap) that have fewer than 5 inbound links and injects a "Related: [Title]" block at the bottom of each.

## The Numbers After 14 Months

| Metric | Before Automation | After Automation |
|--------|-------------------|------------------|
| Weekly publishing time | 18 hours | 3.5 hours |
| Posts per month | 8 | 14 |
| Meta description coverage | 60% | 100% |
| Internal links per post | 1.2 (manual) | 4.7 (automated) |
| Social posts per article | 0 (forgot) | 12 (3 platforms × 4 variations) |
| Droplet cost | $0 | $6/month |
| Zapier cost | $0 | $29/month (Professional plan) |

The 75% increase in output didn't come from writing faster—it came from eliminating the "I'll do the technical stuff tomorrow" backlog that used to stall 40% of drafts.

## The Honest Limitation

**The system cannot judge quality.** It publishes exactly what I give it. Three times in 14 months, I've had a post go live with a broken code block or a missing image because the markdown rendered fine in Obsidian but the WordPress block parser choked on an edge case. My pipeline has zero content validation—no readability scoring, no fact-checking, no "does this actually answer the search intent" layer.

I solved this by adding a manual gate: `status: ready` only gets set after I preview the rendered HTML in a local WordPress instance (Docker container, 2-minute spin-up). But that adds 15 minutes per post. Some weeks I skip it when I'm behind, and that's when errors slip through.

The trade-off is explicit: I accept occasional formatting bugs in exchange for never having to manually upload an image or write a meta description again. If you need zero-defect publishing, this architecture needs a validation layer I haven't built yet.

## What I'd Build Next

If I had another 40 hours to invest, I'd add:

1. **Pre-publish validation** — A headless Chrome check that renders the post in a staging environment and flags broken blocks, missing alt text, or word count deviation >15% from target
2. **Keyword cannibalization alert** — Cross-reference new post's target keyword against existing posts' ranking keywords (via Search Console API) before publishing
3. **Automated content refresh** — Quarterly scan for posts older than 18 months with declining traffic, flag for update with current data/links

But the current system has paid for its own complexity many times over. The 14.5 hours I get back each week go into the only part that can't be automated: thinking through what to write next.
