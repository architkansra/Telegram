# Content automation

# I Automated 80% of My Content Pipeline and Kept the Quality

Six months ago I was spending 14 hours a week publishing blog posts, social snippets, and newsletter blurbs across three sites. Now I spend about 3 hours. The remaining time goes to strategy and editing, which is the part that actually matters.

Here is the exact pipeline I use, what it costs, and the one place where automation still bites me.

## The Stack

- **Notion** as the single source of truth (free tier works)
- **Make.com** for orchestration (free tier covers ~1,000 ops/month; I pay $9/month for 10,000)
- **OpenAI API** for first drafts (gpt-4o-mini at roughly $0.00015 per 1K input tokens, so about $4/month total)
- **WordPress REST API** for publishing
- **Buffer** for social scheduling ($6/month)

Total running cost: about $19/month. The Make.com scenario is the backbone.

## Step 1: Ideation Into a Queue (10 minutes, once a week)

I keep a Notion database called "Ideas." Each row has a title, a one-sentence angle, a target keyword, and a priority (1-3). I dump ideas as they come, but the weekly 10-minute session is where I rank them.

I never let automation decide what to write. That is the job I refused to hand over. The pipeline only ever processes rows I have manually flagged "Ready."

## Step 2: Draft Generation (automated)

When a row flips to "Ready," a Make.com webhook fires. The scenario does four things in sequence:

1. Pulls the title, angle, and keyword from Notion.
2. Sends a structured prompt to OpenAI: target audience, tone (practitioner, first-person), required sections, word count (800-1200), and a list of subtopics to cover.
3. Receives the draft and writes it back into a Notion "Drafts" database as a new page.
4. Sets the row status to "Needs Edit."

The prompt is the whole game. A bad prompt produces filler. Mine includes a hard rule: "Every section must contain at least one specific number, tool name, or step. If you cannot produce one, skip that section." That single constraint cut my editing time in half.

## Step 3: Human Edit (the 3 hours)

This is where I actually work. I read each draft, fix anything wrong, add the personal details the model cannot know (my own numbers, my own mistakes), and cut anything generic. I also add screenshots and code snippets manually.

A good draft takes me 20 minutes to edit. A bad one takes 40, and I throw out roughly one in five drafts entirely. That is the trade-off I accepted: automation increases throughput but produces some dead content. I would rather edit 5 drafts in 100 minutes than write 4 from scratch in 400.

## Step 4: Publish and Repurpose (automated)

When I flip a Notion draft to "Approved," Make.com:

1. Pushes the final markdown to WordPress via the REST API with the title, slug, tags, and featured image URL.
2. Generates three social snippets (one per platform) from the article's H2 headings and a 280-character summary.
3. Schedules them in Buffer across three days.
4. Creates a newsletter blurb and drops it into a Notion "Newsletter Queue" page.

I review the social snippets before they go live. The queue sits at 4-6 items, so if I skip a week of writing, the social side keeps posting.

## The Numbers

Before automation: 14 hours/week, 4 posts/week, ~$0 cost (just my time).
After: 3 hours/week, 6 posts/week, ~$19/month in tools.
That is roughly a 5x improvement in posts-per-hour, and the quality is higher because my attention concentrates on editing rather than staring at blank pages.

## The Honest Limitation

Automation is only as good as the inputs. When my idea queue runs dry, the pipeline produces nothing. Twice this year I let the queue empty, and the whole system sat idle for two weeks while I scrambled to refill it. The automation does not create ideas, taste, or judgment. It just moves content faster through stages that used to be manual.

The second problem: drafts drift toward sameness. If I feed the same prompt style for months, the articles start sounding identical. I rotate the prompt every 6 weeks and keep a "banned phrase" list that grows over time.

## If You Are Starting

Do not build the full pipeline first. Start with step 2 only: a single Notion database, one Make.com scenario, one OpenAI call. Get 10 drafts through it. If the editing time does not drop measurably, fix the prompt before adding more automation. Every layer you add multiplies debugging time, and a broken four-step scenario at midnight is worse than a manual process that always works.
