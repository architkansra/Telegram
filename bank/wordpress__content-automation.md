# Content automation

# How I Automated 80% of My Content Workflow Without Losing Quality

I run a niche blog network that publishes 15 to 20 articles per week across four sites. For the first two years, I did everything by hand: research, drafting, editing, image sourcing, scheduling. It took me roughly 30 hours a week just on content production. Today it takes me about 6 hours. Here is exactly how I got there, what tools I use, and where the system still breaks.

## The Core Problem With Manual Content Production

When I tracked my time in detail for a month, the breakdown surprised me:

- Topic research and keyword validation: 25%
- First draft writing: 40%
- Editing and fact-checking: 20%
- Formatting, images, and scheduling: 15%

Writing the draft was the biggest chunk, but it was not the only bottleneck. Context switching between research, writing, and formatting cost me an extra 10 to 15 minutes per article. Over 20 articles, that is nearly 5 hours of friction per week.

My goal was not to replace myself. It was to remove the repetitive mechanical work and keep the strategic decisions in my hands.

## The Stack I Actually Use

After testing more tools than I care to admit, I settled on a five-layer pipeline:

**Layer 1: Topic and keyword discovery.** I use Ahrefs for keyword data and a simple Google Sheets template to score topics by search volume, competition, and commercial intent. Each topic gets a priority score from 1 to 10. I batch this into a two-hour session every two weeks and export 30 to 40 approved topics.

**Layer 2: Research brief generation.** For each approved topic, I generate a structured brief using a custom template. The brief includes the target keyword, three to five secondary keywords, the search intent, a suggested outline, and three to five competitor URLs to reference. I use a combination of SERP scraping and a prompt that extracts headings and key points from top-ranking pages. This takes about 2 minutes per brief instead of 15.

**Layer 3: First draft.** This is where most people go wrong. I do not paste a prompt into a chat interface and publish the output. I use an API-based workflow that feeds the research brief into a structured generation prompt with specific constraints: word count range, required sections, tone guidelines, and a list of claims that must be sourced. The output is a rough draft, not a finished article. It handles the 80% of structure and flow that follows predictable patterns, and I handle the 20% that requires judgment.

**Layer 4: Editing and fact-checking.** I run every draft through a two-pass review. Pass one checks factual accuracy, citations, and logical coherence. Pass two is a readability and voice polish. I use Grammarly for surface-level issues and read every article out loud at least once. This is non-negotiable. I have caught hallucinated statistics and invented quotes that looked plausible on first read.

**Layer 5: Formatting and publishing.** I use a Python script that converts markdown to WordPress blocks, auto-generates a meta description, creates a featured image placeholder, and schedules the post in WordPress via the REST API. What used to take 10 minutes per article now takes 30 seconds.

## The Numbers After Six Months

| Metric | Before Automation | After Automation |
|--------|-------------------|------------------|
| Hours per week on content | 30 | 6 |
| Articles published per week | 15 | 20 |
| Average time per article | 90 minutes | 18 minutes |
| Organic traffic (monthly) | Baseline | +34% |
| Average time on page | 2:10 | 2:08 |
| Bounce rate | 62% | 64% |

Traffic went up because I could publish more. Engagement metrics stayed nearly flat, which tells me the automated drafts were not noticeably worse in quality. The slight increase in bounce rate I attribute to publishing more articles on long-tail topics with less overall search demand, not to quality degradation.

## The Workflow in Practice: A Single Article

Here is what a typical article looks like from start to finish.

**Step 1: Select a topic.** I pull from my pre-scored topic bank. I pick one with a priority score of 7 or above. (2 minutes)

**Step 2: Generate the brief.** I run my brief template against the keyword. It pulls SERP data and outputs a structured document. (2 minutes)

**Step 3: Generate the draft.** I feed the brief into my generation pipeline with a prompt that specifies: introduction hook, 4 to 6 H2 sections, a conclusion with a takeaway, and a FAQ section with 3 questions. The generation takes about 90 seconds. (2 minutes)

**Step 4: Edit.** I read the draft, verify every factual claim, rewrite any section that feels generic, and add personal anecdotes or data points. (10 minutes)

**Step 5: Format and schedule.** I run the Python script and review the preview in WordPress. (2 minutes)

Total: roughly 18 minutes per article. The manual version was closer to 90.

## Where the System Still Breaks

I want to be honest about the failure modes because I wasted money on tools that promised more than they delivered.

**Hallucinated citations.** The draft generator will confidently cite studies that do not exist. Every statistic and citation gets verified by hand. No exceptions. I have a rule: if I cannot find the original source in under 3 minutes, I cut the claim.

**Tone drift.** Automated drafts tend toward a neutral, slightly generic voice. For sites where personality is the differentiator, this is a real problem. I spend extra editing time injecting voice into certain niches and accept that those sites will never reach the same efficiency multiplier.

**Template fatigue.** If every article follows the same outline structure, readers notice. I rotate between four outline templates and manually vary the structure on roughly 20% of articles. This costs time but keeps the content from feeling formulaic.

**Image sourcing.** I have not fully automated image creation. I use a combination of stock photo sites and Canva templates, and this remains a manual bottleneck. I estimate image handling costs me 2 to 3 minutes per article, which is the single largest remaining time sink.

## What I Would Do Differently Starting Over

If I were building this system from scratch today, I would make three changes.

First, I would invest in the brief template before building any automation. The quality of the generated draft is almost entirely determined by the quality of the brief. A vague brief produces a vague article. I spent two weeks refining my brief format and it paid off more than any other single change.

Second, I would set up fact-checking guardrails earlier. I
