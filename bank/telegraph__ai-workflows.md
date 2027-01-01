# AI workflows

# My AI Workflow for Automated Content Earnings

I run a small publishing operation that turns raw ideas into paid content without me writing every sentence from scratch. The system is not fully autonomous, but it handles the repetitive parts so I can focus on editing and strategy. Here is the exact workflow I use, including the tools, the numbers, and the one trade-off I accept.

## 1. Capture ideas in a single inbox

I collect every potential topic in a Notion database. Each entry has a title, a one-sentence hook, and a status field. When I mark an item as "Ready," a webhook sends it to Make (formerly Integromat). I review this inbox once a week and usually pull three to four ideas that fit my niche.

## 2. Research with an AI browsing tool

For each approved idea, I feed the topic into Perplexity and ask it to return five recent sources with direct links. I copy those links into a Google Sheet. Make watches that sheet and pulls the page text using a scraping module. This gives me raw material without me opening ten browser tabs manually.

## 3. Generate a first draft through the OpenAI API

I send the scraped research to GPT-4 through the OpenAI API with a structured prompt:

- Role: Expert editor in [my niche]
- Task: Write an 800-word article based on the attached research
- Constraints: No bullet lists in the introduction, maximum two sentences per paragraph, include one statistic with a citation
- Temperature: 0.7
- Max tokens: 1,500

The API returns a draft in under a minute. I save it as a Google Doc and mark the Notion item as "Drafted."

## 4. Edit for voice and accuracy

This is the step I cannot outsource to the model. I read the draft aloud, cut repetitive transitions, and replace generic examples with one specific case study from my own experience. I also verify every statistic against the source links. This editing pass takes me about 25 minutes per article.

## 5. Publish and distribute automatically

Once the draft is final, I copy it into WordPress and set the post to publish on a Tuesday or Thursday morning. Make then takes the published URL and creates three social-media posts: one for X, one for LinkedIn, and one for a newsletter draft in ConvertKit. I schedule those to go out over the following seven days.

## 6. Insert monetization links

I use Text Blaze snippets to drop affiliate links and product mentions into the finished article. Each snippet expands into a pre-written disclosure sentence plus my tracking link. I place two links per article, usually in the first third and near the conclusion.

## The honest limitation

The trade-off is that automation handles volume, not voice. The first draft always reads like it was written by an assistant who has never met my audience, so I must spend at least 20 to 30 minutes rewriting the opening and adding a personal story before the piece feels like mine. If I skip that step, traffic and engagement drop noticeably.

I publish three articles a week using this pipeline. The entire system runs on roughly four hours of my time each week, split between research review, editing, and final quality checks. The rest is handled by the workflow.
