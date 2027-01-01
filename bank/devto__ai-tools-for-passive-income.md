# AI tools for passive income

# How I Use AI Tools to Build Passive-Income Sites

I publish a network of niche sites that earn affiliate revenue, and I write almost none of the content by hand anymore. My setup uses a small set of AI tools glued together with scripts, and it runs on a schedule without me touching it daily. It is not fully hands-off forever, but the daily workload is close to zero once the pipeline is built.

## The stack I actually use

I run four tools in a loop:

1. **Anthropic API** (via Python) for long-form article generation.
2. **GitHub Actions** to trigger the pipeline on a timer.
3. **Ghost** as the publishing platform, using its Admin API to create and schedule posts.
4. **Gumroad** for the digital product that sits behind the affiliate content.

Total monthly fixed cost is under $30, mostly API usage and hosting. The rest is variable based on volume.

## The pipeline, step by step

**Step 1: Keyword queue.**  
I keep a spreadsheet of low-competition long-tail keywords in a specific vertical—usually something with clear buyer intent, like "best [tool] for [specific job]." Each row has a keyword, a target word count, and an affiliate product ID.

**Step 2: Outline generation.**  
A Python script pulls the next keyword from the queue and asks the language model to produce a detailed outline: H2s, H3s, and the key comparison points to hit. I review the outline once before approving it. If it looks thin, I discard it and move to the next keyword.

**Step 3: Section drafting.**  
Instead of asking for a 2,000-word article in one prompt—which usually turns generic—I generate each section separately. The script loops through the outline, sending one section prompt at a time with context from previous sections. This keeps the tone consistent and reduces repetition.

**Step 4: Affiliate insertion.**  
A post-processing script swaps placeholder tokens like `[AFF_LINK]` with my actual tracking URLs. It also adds a disclosure paragraph at the top of every post.

**Step 5: Publish and schedule.**  
The script pushes the finished markdown to Ghost through its Admin API. I set the publish date to a future slot so the site updates on a cadence even when I am not working.

**Step 6: Product funnel.**  
Inside the article, I link to a Gumroad product that solves the same problem more directly. The affiliate links capture passive clicks; the product captures higher-margin sales from readers who want a faster solution.

## What the numbers look like

At my current volume, I publish roughly 40 articles per month across three sites. The API cost per finished article is about $0.12 to $0.20, depending on length. My time cost is about 30 minutes per week for queue management and spot-checking output.

Affiliate commissions vary by niche, but I aim for at least one conversion per 1,000 page views. The digital product converts higher—usually between 1% and 3% of traffic that reaches the landing page—so even modest traffic supports the stack.

I do not promise passive income from day one. The first twenty articles on a new site usually earn nothing. Revenue starts appearing after the content is indexed and has aged enough to rank, which means the first months are mostly setup with little return.

## The honest limitation

AI-generated content can rank, but it rarely stands out without human editing. My biggest ongoing cost is not money; it is the time I spend rewriting introductions, fact-checking product claims, and adding original screenshots or comparison tables. If you publish completely unedited AI output, you risk thin-content penalties and low trust, which kills
