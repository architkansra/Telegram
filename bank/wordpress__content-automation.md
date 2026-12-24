# Content automation

# How I Automated 80% of My Content Workflow (And What Still Needs a Human)

When I first started publishing regularly, every post took me roughly six hours from idea to live page. Research, drafting, formatting, internal links, SEO meta, social snippets — it all added up. I was publishing once a week and burning out. The fix wasn't working harder; it was automating the mechanical parts and keeping my energy for the parts that actually mattered.

This is the exact pipeline I built, what it costs, and where I refuse to let automation take over.

## The stack I settled on

I tested a lot of tools before landing on a combination that didn't break every other week. Here's what stuck:

- **Make.com** (formerly Integromat) for orchestration — $9/month on the Core plan
- **Feedly Pro** for topic discovery — $6/month
- **OpenAI API** (GPT-4o) for first-draft generation — roughly $18/month at my volume
- **Rank Math** on WordPress for SEO meta and schema
- **Buffer** for social distribution — $6/month on the Essentials plan

Total tooling cost: about $47/month. At my publishing cadence, that works out to less than the cost of a single freelance article.

## The pipeline, step by step

### 1. Topic discovery (fully automated)

I maintain a Feedly board with about 40 RSS feeds across my niche — industry blogs, competitor sites, and a few trade publications. Feedly's AI (Leo) filters for keywords I care about and surfaces 8–12 candidate topics per week.

A Make.com scenario runs every Monday morning. It pulls the new items from Feedly via API, deduplicates them against a Google Sheet I use as a content ledger, and writes the fresh candidates into a "Topic Inbox" tab. I spend about 20 minutes reviewing and tagging the ones worth pursuing. That's the first human checkpoint, and it's the only one in the discovery phase.

### 2. Brief generation (semi-automated)

For each approved topic, I have a Make.com module that calls the OpenAI API with a structured prompt. It generates an outline with H2s, suggested internal link targets (pulled from a list of my existing posts in the Sheet), and a target keyword set. The output lands in a Google Doc template.

I review the brief in about 10 minutes, adjust the angle if needed, and approve it. The key here: I never let the model pick the angle. It proposes structure; I decide the thesis. That distinction is what keeps the final posts from reading like every other AI-generated article on the topic.

### 3. First draft (automated, then heavily edited)

Once the brief is approved, Make.com triggers another API call that generates a 1,200–1,600 word first draft. It follows the outline, includes the suggested links, and writes a meta description. The draft lands in the same Google Doc.

Here's the honest part: the first draft is rarely publishable. It's usually 70% right on structure, 50% right on voice, and about 30% right on factual depth. I spend 45–60 minutes rewriting sections, adding personal anecdotes, correcting anything that sounds generic, and injecting the specific numbers and examples that only I have. That's where the article becomes mine.

I tried skipping the rewrite phase once. The post ranked on page three for two weeks and then dropped. The traffic difference between a lightly edited AI draft and a genuinely rewritten piece, in my experience, is roughly 3–4x in organic sessions. That single experiment convinced me the editing step is non-negotiable.

### 4. Formatting and SEO (fully automated)

I use a Make.com scenario that takes the approved Google Doc, converts it to HTML, and creates a WordPress draft via the REST API. Rank Math's API integration fills in the SEO title, meta description, focus keyword, and schema markup based on fields I pass in the scenario.

Images are the one manual exception. I pull from Unsplash or use my own screenshots, then compress with ShortPixel. I've tried automated image sourcing and it always looks off-brand, so I stopped.

### 5. Scheduling and distribution (fully automated)

Posts go live Tuesday and Thursday at 8:00 AM in my timezone. Buffer picks up the published post via RSS and queues social snippets across LinkedIn, X, and Threads. I write the social copy templates myself — three variations per platform — and Buffer rotates them.

## Where I draw the line

Three things I will not automate, no matter how good the tools get:

**Original insight.** The model can summarize what exists. It cannot tell you what I learned the hard way. Every post needs at least one paragraph that only I could have written — a specific mistake, a number from my own analytics, a tool I abandoned and why.

**Fact-checking.** AI drafts hallucinate confidently. I've caught fabricated statistics, misattributed quotes, and invented tool features. Every claim with a number gets verified against the original source before publishing. This adds about 15 minutes per post and has saved me from at least two embarrassing errors.

**Tone calibration.** My readers expect a certain voice — direct, slightly
