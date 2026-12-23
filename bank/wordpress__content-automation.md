# Content automation

# How I Automated 60% of My Content Publishing Workflow Without Losing Quality

I run three niche sites that publish roughly 24 posts per month combined. Two years ago, every post went through the same manual pipeline: research, outline, draft, edit, format, schedule, promote. Each one took about 3.5 hours. At 24 posts, that was 84 hours a month just on publishing. Now I'm down to about 34 hours, and the quality score I track in Surfer hasn't dropped.

Here's the exact automation stack and the one place where I still refuse to hand things over.

## The Three Bottlenecks I Targeted First

Before automating anything, I logged where my hours actually went for one full month. The breakdown surprised me.

- **Research and outlining:** 1.2 hours per post
- **Drafting:** 1.4 hours per post
- **Editing and formatting:** 0.9 hours per post

I did not automate drafting. I automated the work around drafting, and that is the distinction that matters.

## Step 1: Research and Outline Automation

I built a Zapier workflow that triggers when I add a new topic to a Google Sheet row. The workflow runs three actions in sequence.

First, it calls a Google Docs template that contains my standard outline structure: H2 sections, FAQ block, conclusion slot, and a "sources needed" checklist. Second, it queries a SerpAPI endpoint to pull the top five ranking URLs for the keyword, extracts their H2s, and appends them to the doc as a "competitor coverage" reference list. Third, it creates a task in ClickUp with the doc link, due date, and priority.

The result: my outline is 80% built before I open the document. I still spend about 15 minutes adjusting structure, but I was spending an hour before.

## Step 2: Editing and Formatting Automation

This is where I saved the most time. I use a combination of three tools chained together.

**Wordable** pulls finished Google Docs into WordPress as clean HTML. I tested it against manual copy-paste for 30 posts and found it preserved heading hierarchy, internal links, and image alt text correctly 27 out of 30 times. The three failures were all table formatting issues, which I now handle with a pre-publish checklist.

**Rank Math** auto-generates the meta description and slug from the title using a template I configured: `[Primary Keyword] — [Short Benefit Phrase]`. I review every one, but I no longer write them from scratch.

**Canva bulk create** generates featured images. I have a template with a fixed layout, font stack, and color palette. I upload a CSV with titles and keywords, and it produces 20 images in about four minutes. Previously, each image took 12 minutes in Photoshop.

Between these three, formatting dropped from 0.9 hours to roughly 12 minutes per post.

## Step 3: Scheduling and Promotion Automation

I schedule posts in WordPress at fixed time slots: Tuesday and Thursday at 9 AM in the site's primary timezone. I do not vary this. Consistency matters more than timing optimization for the traffic levels I work at.

For promotion, I use **Buffer** with a queue. When a post publishes, a webhook fires and creates a Buffer draft with the title, URL, and a pre-written social template that pulls the first 120 characters of the excerpt. I review and approve these in a batch on Monday mornings. Approval takes about two minutes per post.

I also have an automated email that goes to my newsletter list. It pulls the title, featured image, and the first two paragraphs of the post using an RSS-to-email flow in **ConvertKit**. I set this up once and have not touched it since.

## What I Deliberately Did Not Automate

I want to be clear about the boundary, because I think it is the most important part of this entire setup.

I do not use AI to write the body of my posts. I tried it. I tested three different tools across 15 posts and measured engagement metrics: time on page, scroll depth, and return visitor rate. Every AI-drafted post underperformed my human-drafted posts by 15 to 25 percent on time on page. The writing was competent but thin. It answered the question without adding anything the reader could not find in the first three search results.

My drafting process is still manual. I write the intro, the body sections, and the conclusion myself. What I automated is everything that happens before and after the writing. That is where the 60% time savings came from, and it is where I think most content operators should look first.

## The Honest Trade-Off

Automation introduces a new failure mode: **silent breakage**. When a Zap breaks or a Wordable sync fails, the post still gets published, just in a degraded state. I have had posts go live without meta descriptions, without featured images, and once without any internal links because a Google Docs formatting step stripped the link markup.

My fix is a 14-point pre-publish checklist that I run through in about six minutes. It covers: title tag, meta description, slug, featured image, alt text, H2 structure, internal links, external links, FAQ block, schema, canonical URL, category, tags, and publish date. I do not skip it. Ever.

The trade-off is this: automation saves me 50 hours a month, but it costs me 6 hours a month in maintenance and checklist discipline. Net gain is still massive, but it is not zero-maintenance. Anyone who tells you their content automation runs itself is either lying or has not checked their published posts in a while.

## My Current Numbers

- Posts per month: 24 across 3 sites
- Time per post before automation: 3.5 hours
- Time per post now: 1.4 hours
- Automation stack cost: $187 per month (Zapier, Wordable, Buffer, Canva Pro, SerpAPI)
- Quality metric: Surfer content score average of 78 before, 76 now

The two-point drop in Surfer score is real and I monitor it. If it drops below 70 on any post, I investigate. So far, it has not.

## Where to Start If You Are Doing This From Scratch

Pick one bottleneck. Not three. One.

For most people, that is formatting and publishing. It is the most mechanical, the least creative, and the easiest to hand off to a tool without quality loss. Set up Wordable or a similar doc-to-WordPress bridge, configure your SEO plugin templates, and build a pre-publish checklist before you automate anything else.

Then measure for 30 days. Track time per post and one quality metric. If both move
