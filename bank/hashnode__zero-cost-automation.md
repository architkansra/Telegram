# Zero-cost automation

# How I Automated My Entire Content Pipeline for $0 (And the One Thing That Still Requires Manual Work)

I used to spend 6 hours every Sunday prepping content for the week. Now it takes 45 minutes. The difference isn't a fancy SaaS subscription—it's stitching together free tiers of tools that already exist.

Here's the exact setup, the numbers, and where it still breaks.

## The Pipeline Overview

**Input:** Raw ideas in Obsidian → **Process:** Automated formatting, scheduling, cross-posting → **Output:** Published on Hashnode, Dev.to, Medium, and LinkedIn simultaneously.

Total monthly cost: $0.  
Total tools: 7 (all free tiers).  
Maintenance: ~2 hours/month fixing edge cases.

## Tool Stack & Why Each

| Tool | Free Tier Limit | What It Handles |
|------|-----------------|-----------------|
| **Obsidian** | Unlimited local files | Writing, linking, tagging, front matter |
| **GitHub Actions** | 2,000 min/mo (public repos) | Build, transform, deploy |
| **Netlify** | 100 GB bandwidth/mo | Hosting the static site + form handling |
| **Zapier** | 100 tasks/mo | Cross-posting to Dev.to, Medium, LinkedIn |
| **Cloudinary** | 25 GB storage, 25 GB bandwidth | Image optimization + CDN |
| **RSS.app** | 5 feeds, 100 items/feed | Generating RSS from any page |
| **Buttondown** | 1,000 subscribers | Newsletter dispatch from RSS |

All free tiers. No trials. No credit cards.

## Step 1: Obsidian as the Single Source of Truth

Every article starts as a markdown file in `/vault/articles/`. Front matter is non-negotiable:

```yaml
---
title: "Actual Title Here"
description: "160 chars max for SEO"
tags: ["automation", "productivity", "github-actions"]
canonical_url: "https://mysite.com/articles/actual-title-here"
publish_date: 2024-01-15
status: "draft"  # or "ready"
crosspost: ["devto", "medium", "linkedin"]
cover_image: "cover.png"
---
```

I enforce this with a **Templater** template (Obsidian plugin, free). Press `Ctrl+T`, pick "Article Template," done. No missing fields.

**Concrete detail:** I keep a `/vault/templates/article.md` with the exact front matter above plus a `# Outline` section and `## Draft` heading. Muscle memory handles the rest.

## Step 2: GitHub Actions Does the Heavy Lifting

Repository structure:

```
repo/
├── .github/workflows/
│   ├── publish.yml
│   └── crosspost.yml
├── articles/          # synced from Obsidian via git
├── scripts/
│   ├── build.js
│   ├── validate-frontmatter.js
│   └── generate-rss.js
└── public/            # Netlify deploy target
```

**publish.yml** triggers on push to `main` when any file in `articles/` changes with `status: ready`:

```yaml
name: Publish to Netlify
on:
  push:
    branches: [main]
    paths:
      - 'articles/**'
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with: { node-version: '20' }
      - run: npm ci
      - run: node scripts/validate-frontmatter.js
      - run: node scripts/build.js
      - run: node scripts/generate-rss.js
      - uses: netlify/actions/cli@master
        with:
          args: deploy --prod --dir=public
        env:
          NETLIFY_AUTH_TOKEN: ${{ secrets.NETLIFY_AUTH_TOKEN }}
          NETLIFY_SITE_ID: ${{ secrets.NETLIFY_SITE_ID }}
```

**validate-frontmatter.js** catches my own mistakes before they hit production:

```javascript
const fs = require('fs');
const matter = require('gray-matter');
const REQUIRED = ['title', 'description', 'tags', 'canonical_url', 'publish_date', 'status'];

fs.readdirSync('articles').forEach(file => {
  if (!file.endsWith('.md')) return;
  const content = fs.readFileSync(`articles/${file}`, 'utf8');
  const { data } = matter(content);
  REQUIRED.forEach(field => {
    if (!data[field]) throw new Error(`${file} missing required field: ${field}`);
  });
  if (data.status === 'ready' && !data.crosspost) {
    console.warn(`${file}: ready but no crosspost targets defined`);
  }
});
```

This has saved me **at least 12 broken deploys** in the past year.

## Step 3: Build Script Handles the Messy Stuff

`build.js` does three things Eleventy or Astro would do, but in 80 lines of Node I actually understand:

1. **Converts Obsidian wikilinks** `[[My Note]]` → `[My Note](/articles/my-note)`
2. **Optimizes images** via Cloudinary upload (script below)
3. **Writes final HTML** to `public/articles/{slug}/index.html`

Cloudinary upload snippet (runs inside build.js):

```javascript
const cloudinary = require('cloudinary').v2;
cloudinary.config({
  cloud_name: process.env.CLOUDINARY_CLOUD_NAME,
  api_key: process.env.CLOUDINARY_API_KEY,
  api_secret: process.env.CLOUDINARY_API_SECRET
});

async function optimizeImage(localPath, slug) {
  const result = await cloudinary.uploader.upload(localPath, {
    folder: `articles/${slug}`,
    transformation: [
      { width: 1200, crop: 'limit' },
      { quality: 'auto:good' },
      { fetch_format: 'auto' }
    ]
  });
  return result.secure_url;
}
```

**Numbers:** Average cover image drops from 2.3 MB → 180 KB. PageSpeed image score: 98/100. Cloudinary free tier handles ~400 articles before hitting limits.

## Step 4: Cross-Posting via Zapier (The Brittle Part)

RSS feed from Netlify → Zapier → Dev.to API, Medium API, LinkedIn API.

**Zap 1:** New RSS item → Create Dev.to post  
**Zap 2:** New RSS item → Create Medium post  
**Zap 3:** New RSS item → Create LinkedIn post

Each Zap uses a **Code by Zapier** step to strip front matter and keep only the article body. Dev.to and Medium accept canonical URLs automatically. LinkedIn requires manual thumbnail selection—**this is the manual step I haven't automated**.

**Task count:**
