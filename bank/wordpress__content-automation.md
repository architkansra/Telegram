# Content automation

# Content Automation: The Workflow I Actually Use to Publish 12 Posts a Week Without Burning Out

I run three niche sites and a client newsletter. For two years I hand-wrote everything, and the math never worked: 4-6 hours per post, 20 posts a week, no sleep. Content automation didn't replace my writing. It removed the parts of writing I was worst at — research assembly, first-draft scaffolding, image sourcing, and scheduling — and left me with the part only a human can do: judgment.

Here is the exact stack and sequence I use right now.

## What I actually automate (and what I refuse to)

Automated: topic clustering, outline generation, first-draft text, internal link suggestions, featured image selection, meta descriptions, and publishing to WordPress via the REST API.

Not automated: the thesis, the intro paragraph, the conclusion, any claim with a number, and the final read-through. If I let the machine own the thesis, the site drifts toward generic mush within a month. I learned that the hard way on site two.

## The stack

- **Keyword and topic data:** Ahrefs for keyword difficulty, Google Trends for direction, AnswerThePublic for question mining. I export CSVs weekly.
- **Drafting engine:** A custom prompt chain in Claude with a 4,000-word system prompt containing my voice guide, banned phrases, and 12 example posts. Output is markdown.
- **CMS layer:** WordPress with the REST API, WP-CLI on the server, and a small Python script using `requests` and `python-frontmatter`.
- **Images:** Unsplash API for stock, plus a Canva template for featured images with a fixed brand frame.
- **Scheduling:** A cron job at 06:15 and 14:30 local time. Two posts a day, six days a week.

Total monthly cost: roughly $140 for Ahrefs, $20 for Claude API usage, $0 for everything else. That's the number that matters — if automation costs more than a freelance writer at $0.08/word, you're doing it wrong.

## The workflow, step by step

1. **Sunday: topic batch.** I pull 30 keywords from Ahrefs with KD under 30 and volume over 200. I group them into 6 clusters of 5. Each cluster becomes one pillar post plus four supporting posts. This takes 45 minutes.

2. **Sunday afternoon: outlines.** I feed each cluster into the prompt chain. It returns a markdown outline with H2/H3 structure, suggested internal links to existing posts, and a list of questions the post must answer. I edit these by hand — usually 10 minutes each, 60 minutes total. This is where I kill bad ideas.

3. **Monday-Wednesday: drafts.** The chain generates a first draft from the approved outline. I do not read it yet. I store it in a `/drafts` folder as markdown with YAML frontmatter: title, slug, categories, tags, target keyword, internal links array.

4. **Thursday: human pass.** I read each draft top to bottom. I rewrite the intro, the conclusion, and any paragraph that sounds like a template. I verify every statistic against the source. I add one personal example per post — usually a screenshot, a number from my own analytics, or a mistake I made. This pass averages 25 minutes per post.

5. **Friday: images and metadata.** The Python script reads frontmatter, pulls a Unsplash image matching the target keyword, overlays the Canva template, writes the featured image, and generates a meta description under 155 characters. I spot-check 3 of 12.

6. **Friday 17:00: publish queue.** WP-CLI pushes drafts to WordPress as `pending`. I do a final 60-second skim in the block editor, then flip to `publish` with future dates set by cron.

## The numbers after 14 months

- Posts published: 672
- Average time per post: 38 minutes, down from 4.5 hours
- Organic sessions: up 340% on site one, 180% on site two, 90% on site three (site three is competitive)
- Earnings: ad revenue plus affiliate, roughly $4,200/month total across the three sites, up from $600 before automation
- Failure rate: about 8% of posts need a full rewrite after publishing because the draft quality slipped. I catch most in the Thursday pass, but some escape.

## The honest limitation

Automation compresses your voice. The more you automate, the more your posts converge toward the median of your niche. I measure this with a simple test: every month I pick 5 random posts and read them aloud. If two sound similar, I know the system is homogenizing me. When that happens — and it does, roughly every two months — I stop publishing for a week and write three posts entirely by hand, from a blank document, no outline, no prompt. Those three usually become the best-performing posts of the quarter.

The other cost: you become an editor, not a writer. Some people hate that. I found I enjoy editing more than drafting, but it took six months to stop missing the feeling of starting from nothing. If you love the blank page, automation will feel like a loss even when the numbers improve.

## If you are starting tomorrow

Don't build the whole stack. Build three pieces: a voice guide document (500 words of rules), a single prompt that turns an outline into a draft, and a cron job that publishes one post a week. Run that for 30 days. Measure time saved and traffic. Then add the next piece. The people I've seen fail at this all tried to automate everything in week one and produced 50 posts of garbage that Google quietly deindexed.

One post a week, done well, beats twelve posts a week done badly. The automation is only useful once the manual version already works.
