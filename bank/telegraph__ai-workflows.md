# AI workflows

# How I Built an AI Workflow That Actually Saves Me 6 Hours a Week

Most AI workflow advice is really just "use ChatGPT more." I tried that for a month and gained nothing. What finally worked was treating AI like a junior employee with a narrow job description, a fixed checklist, and a review step I refuse to skip.

Here is the exact workflow I run for producing long-form articles, emails, and research briefs. It is not clever. It is boring, repeatable, and it saves me roughly six hours a week compared to doing the same output by hand.

## The Core Idea: Split Work Into Three Buckets

Before touching any tool, I sort every task into one of three buckets.

1. **Automate fully.** Mechanical tasks with a clear right answer. Formatting, summarizing meeting notes, extracting action items, renaming files, generating meta descriptions.
2. **AI-draft, human-finish.** Tasks where speed matters more than voice. First drafts of emails, outline generation, bullet-to-paragraph expansion, code snippets.
3. **Human-only.** Anything where my judgment is the product. Final edits, client-facing strategy, anything with legal or financial consequences, anything I would be embarrassed to have wrong.

The mistake I made early was putting category-three tasks in bucket two. AI is not a strategist. It is a very fast typist with a good memory.

## My Weekly Stack

I use four tools, each with one job. Resist the urge to add more.

- **Claude** for long-form drafting and reasoning. I pay for the pro tier. It handles 2,000-word drafts without losing the thread, and it follows a style guide if you paste it in.
- **ChatGPT** for quick transformations. Converting bullet points to prose, rewriting a paragraph in a different tone, generating five headline variations. Fast, disposable, low-stakes.
- **Perplexity** for research with citations. I do not trust any AI's facts without a source. Perplexity at least gives me links I can click and verify in 30 seconds.
- **Zapier** for the glue. Not AI at all, just automation. When a new row lands in my content spreadsheet, Zapier creates a draft document, applies a template, and pings me on Slack.

That last piece matters more than people expect. The AI tools are useless if I have to manually trigger each step. The workflow runs itself; I just show up to review.

## The Actual Workflow, Step by Step

Let me walk through producing one article, which is my most common task.

**Step 1: Brief creation (5 minutes).** I fill out a simple template: topic, audience, desired word count, tone, three things the article must include, three things it must avoid. This goes into a Google Sheet row. Zapier sees the new row and creates a Google Doc with the template pre-loaded.

**Step 2: Research (15 minutes).** I open Perplexity and run three to five queries. I collect facts, statistics, and counterarguments. I paste the links and key quotes into the doc under a "Sources" section. I verify every number by clicking through. This step is non-negotiable. I have caught hallucinated statistics in AI output more times than I can count, and I refuse to publish them.

**Step 3: Outline (5 minutes).** I paste my brief and research notes into Claude with this prompt: "Create a detailed outline for a 1,200-word article. Include a hook, three main sections with sub-points, and a conclusion. Do not write the article yet." I get back a structure. I edit it heavily, usually cutting two sections and reordering one.

**Step 4: Draft (10 minutes of my time, 3 minutes of AI time).** I paste the approved outline back in and ask Claude to write the full draft, section by section, following the style guide I keep in a pinned note. I ask for one section at a time so I can steer before it goes too far off course.

**Step 5: Human edit (25 minutes).** This is where the real work happens. I read the draft top to bottom, fix the voice, cut the fluff, check every claim against my sources, and rewrite the intro and conclusion by hand. AI intros are always weak. Always.

**Step 6: Polish (5 minutes).** I run the edited draft through ChatGPT for headline options, meta description, and a TL;DR. I pick the best of five and move on.

Total active time: about 65 minutes for a 1,200-word article that used to take me three hours.

## The Honest Limitation

The workflow has one serious weakness: it degrades if I skip the human edit step. When I am tired or behind, I have published AI drafts with light edits. They read fine. They are also generic, and readers notice. My engagement metrics on those pieces are measurably worse, and I have had two clients ask whether I used AI, which is a question I never want to answer yes to in a client context.

The second limitation is context loss. Claude is good, but if the article runs past 1,500 words, it starts forgetting instructions from the top of the conversation. I work around this by pasting my style guide and brief into every single prompt rather than relying on conversation history. Annoying, but it works.

## Three Rules I Will Not Break

1. **Never publish unedited AI text.** Not even a paragraph. The moment I do, I start losing my voice, and my voice is the only thing that makes my work worth paying for.

2. **Every statistic gets a verified source.** AI tools hallucinate numbers with total confidence. I have seen a fabricated "study from Stanford" that sounded completely real. Click through or do not use it.

3. **One tool, one job.** When I let Claude do research and ChatGPT do long-form drafting, I wasted an hour reconciling different tones and formats. Specialization saves time.

## What To Try This Week

Do not adopt my whole stack. Pick one recurring task that eats your time, classify it into one of the three buckets, and build a single repeatable prompt for it. Run it ten times. Measure whether you actually saved time, not whether it felt productive. If it did not save time, the task probably belongs in bucket three and you should do it yourself.

The goal is not to use
