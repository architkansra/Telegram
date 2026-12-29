# AI tools for passive income

# AI Tools for Passive Income: The Pipeline I Actually Run

I run a small content site that earns between $180 and $420 a month. That is not life-changing money, but it covers my hosting and domain costs roughly ten times over, and I spend about four hours a month maintaining it. The stack is deliberately boring, and most of the leverage comes from using AI as a drafting assistant rather than as a replacement for judgment.

This is the exact pipeline, with the real costs and the real ceiling.

## The Shape of the System

One input (a keyword list), three outputs (articles, images, a digital product), one deployment target (a static site), two revenue channels (display ads and affiliate links plus one $9 template). The rule I follow: AI accelerates production, but a human still owns the outline, the edit, and the claim. That single rule is what keeps the site from reading like every other generated site on the internet.

## Tool Stack and Monthly Cost

- **Keyword research:** Ahrefs free tier plus manual Google autocomplete. I only target terms with keyword difficulty under 20 and estimated volume between 100 and 1,000. Below 100 is not worth the crawl budget; above 1,000 I cannot out-rank established sites.
- **Drafting:** OpenAI API with `gpt-4o-mini`. Cost averages $4 to $7 a month at my volume. I prompt for an outline first, review it, then prompt for section drafts one at a time.
- **Editing:** My own. Non-negotiable. I rewrite intros, cut filler, and add one concrete example per section from my own experience.
- **Images:** Stable Diffusion running locally via Automatic1111 on a machine I already own. Zero marginal cost. DALL-E 3 API is the fallback when I need something photographic and fast, about $0.04 per image.
- **Site:** Hugo with a minimal theme, deployed to Cloudflare Pages. Free tier covers everything I need.
- **Analytics:** GA4 plus Search Console. Both free.
- **Monetization:** Display ads through a mid-tier network, Amazon Associates for the affiliate layer, and a $9 Notion template sold through Gumroad.
- **Automation glue:** A small Python script that reads a CSV of keywords, calls the OpenAI API for drafts, writes markdown files into the Hugo content folder, and commits to Git. About 120 lines of code.

Total out-of-pocket: roughly $12 a year for the domain plus $6 a month for the API. Everything else is free or already owned.

## The Step-by-Step Pipeline

1. **Build the keyword list (90 minutes, once per quarter).** I export 20 to 30 keywords, group them into clusters of 4 to 6 related terms, and assign one cluster per month. Each cluster becomes a pillar page plus 3 supporting articles.
2. **Outline before drafting (10 minutes per article).** I write the H2 structure by hand. This is the single highest-leverage step. AI drafts from a good outline are 80 percent usable; AI drafts from a one-line prompt are 20 percent usable.
3. **Draft section by section (20 minutes per article).** I feed each H2 plus the previous section as context, and ask for 250 to 400 words. Shorter prompts produce tighter copy.
4. **Human edit (25 minutes per article).** I cut the "in conclusion" paragraphs, replace generic examples with specific numbers, and add a limitation or failure I have actually encountered.
5. **Images (5 minutes per article).** One hero image via Stable Diffusion, one screenshot if relevant. Filenames are descriptive because image search traffic is real traffic.
6. **
