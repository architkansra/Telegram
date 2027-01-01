# AI workflows

# My AI Workflow System for Online Income

I used to treat AI like a magic box. I’d type a prompt, copy the output, paste it into a document, then manually format everything before publishing. It worked, but it was slow. I spent more time moving text between apps than actually creating. The breakthrough came when I stopped looking for better prompts and started building workflows—repeatable chains where AI handles the drafts and I handle the decisions.

Here is the system I run, with the exact tools, steps, and numbers behind it.

## Workflow 1: The Content Pipeline

I publish long-form articles and short social posts from a single research input. The chain looks like this:

1. **Research**: I drop a topic into Perplexity and ask for a sourced brief with five key statistics and three counter-arguments.
2. **Outline**: I paste that brief into Claude with a custom instruction set that forces a hierarchical outline with H2 and H3 tags.
3. **Draft**: I feed the outline back to Claude, section by section, asking for 300–400 words per section with a specific tone constraint (no passive voice, no "in conclusion" paragraphs).
4. **Assembly**: I copy the finished sections into Notion, where I have a database property for word count, target keyword, and publishing date.
5. **Human edit**: I spend 30 to 45 minutes per article rewriting the transitions and inserting one personal example. This is non-negotiable. Raw AI output reads like a textbook.
6. **Publish**: I push the final draft to WordPress via Make.com, which also creates a Twitter thread and a LinkedIn post from the article’s key takeaways.

**Numbers**: Before this workflow, one article took me four to five hours. Now I produce five articles per week in roughly four hours total, including edits.

## Workflow 2: Client Onboarding

When a new client signs up, I used to manually send contracts, welcome packets, and intake forms. Now the process runs automatically after the initial payment clears.

1. A Stripe payment triggers a Make.com scenario.
2. Make looks up the client’s answers from the Typeform they completed before paying.
3. GPT-4 drafts a personalized welcome email using those answers—mentioning their industry, their stated goal, and their timeline.
4. Make sends the email through Gmail, creates a client folder in Google Drive, and generates a Notion page with a project checklist.
5. I receive a Slack notification that the onboarding packet is ready for my review.

**Time saved**: About two hours per client. With four clients a month, that is eight hours reclaimed for billable work.

## Workflow 3: Product Review Roundups

I run a small affiliate site that compares software tools. Writing each comparison from scratch was unsustainable, so I built a template-driven loop.

1. I import a spreadsheet of product names, pricing, and core features into Airtable.
2. Make sends each row to GPT with a prompt that writes a 150-word pros/cons summary and a verdict paragraph.
3. I generate one header image per product using Midjourney with a consistent style prompt (flat vector, muted blue palette, white background).
4. I assemble the final page in WordPress using a pre-built comparison block.
5. I add my own affiliate links and a one-sentence disclosure at the top.

**Output**: I can publish twelve reviews in a single afternoon instead of spreading them across two weeks.

## The Honest Limitation

Automation does not remove the need for judgment. If I skip the edit pass, the content sounds generic and readers bounce. I also lose about one morning every quarter when an API connection breaks or a tool changes its pricing tier, forcing me to rebuild
