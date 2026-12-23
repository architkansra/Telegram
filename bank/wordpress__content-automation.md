# Content automation

# How I Automated 80% of My Content Workflow Without Losing My Voice

I run a small publishing operation with three niche sites, and for the first two years I was writing everything by hand. That sounds romantic until you're staring at a blank post editor at 11 PM for the fourth night in a row. Here's the exact system I built to automate the parts of content production that don't need me, while keeping the parts that do.

## The Parts I Actually Automated

I want to be clear up front: I did not automate writing the actual article. I tried that. It read like a Wikipedia summary wearing a trench coat. What I automated instead was the scaffolding around the writing — research gathering, outline generation, image sourcing, internal linking, publishing metadata, and social scheduling.

Here's the breakdown of where my hours went before and after:

- Keyword research and SERP analysis: 45 min → 8 min
- Outline creation: 30 min → 5 min
- Draft writing: 3 hours → unchanged (still mine)
- Editing and formatting: 40 min → 15 min
- Image sourcing and alt text: 25 min → 4 min
- Internal linking: 20 min → 2 min
- Metadata and scheduling: 15 min → 1 min

Total per post dropped from about 5.5 hours to roughly 2.5 hours. That's not magic — it's removing friction.

## The Stack I Use

I'm not going to pretend there's one perfect tool. These are the ones that survived my testing:

**Research and outline: Surfer SEO + a custom Google Sheets scraper.** Surfer pulls the SERP structure for a target keyword and suggests headings and word counts. My scraper pulls the top 10 results' H2 tags into a sheet so I can see the content gaps myself. I still decide what to write; the tools just hand me a map.

**Drafting: Notion with a template system.** I have a post template with pre-built section blocks — intro hook, context paragraph, numbered steps, comparison table, limitation section, CTA. I don't start from a blank page. The template enforces structure so I spend my brainpower on ideas, not formatting.

**Image sourcing: Unsplash API + a small Python script.** The script takes a comma-separated list of search terms, pulls 5 images per term, and drops them into a folder with alt text generated from the filename and my prompt. I review and pick. About 60% make the cut; the rest I replace manually.

**Internal linking: Link Whisper.** This WordPress plugin suggests internal links based on anchor text. It's not perfect — maybe 70% accuracy — but it catches connections I'd miss. I review every suggestion.

**Publishing metadata: Rank Math.** Title tags, descriptions, schema markup, all templated. I still write the actual title; the tool handles the rest.

**Social scheduling: Buffer.** I write a short promo post per platform when I finish the article, queue it, done.

## The Workflow Step by Step

1. **Keyword selection (weekly batch).** I pick 5 target keywords every Sunday using Ahrefs. Not monthly — weekly keeps the queue full without overcommitting.

2. **Research pull (automated).** My scraper runs on a cron job Monday morning and emails me a sheet with SERP data for all 5 keywords.

3. **Outline (10 min per post).** I open Surfer, review the suggested structure, then adjust based on my own judgment. This is where I inject the angle that makes the post mine.

4. **Writing (the human part).** I write in Notion using the template. I aim for 1,200 to 1,800 words. I write in one sitting when possible because context switching kills my voice.

5. **Editing pass.** I read aloud. Always. If I stumble, I rewrite. Then a pass for formatting — bold key phrases, short paragraphs, pull quotes.

6. **Image and link pass.** Run the image script, pick images. Run Link Whisper, accept or reject suggestions.

7. **Publish.** Copy from Notion to WordPress, set metadata via Rank Math, schedule.

8. **Social.** Buffer queue.

Total active time per post: about 2.5 hours. The rest happens on rails.

## The Honest Limitation

Here's the trade-off nobody talks about. Automation makes it easy to produce more content. That is not the same as producing better content. I've caught myself publishing posts that were technically fine but had nothing to say — no original observation, no specific number, no earned opinion. Just structure filled with competent words.

My fix: every post now has to pass one question before I schedule it. "What does this post know that the top 10 SERP results don't?" If I can't answer in one sentence, it goes back. Automation scales your output. It does not scale your thinking. The thinking is still the job.

If you're considering a similar setup, start with the image and linking automation — those have the highest time savings and lowest risk. Add research automation next. Leave the writing alone until you've nailed the parts around it. And never let a tool pick your angle. That's the one thing that can't be automated without losing the thing that makes readers come back.
