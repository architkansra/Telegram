# Content automation

# I Automated 80% of My Content Workflow — Here's What Broke First

I run a small content operation that publishes four long-form pieces per week across two sites. For about a year, I did every step by hand: keyword research, outlining, drafting, editing, formatting, scheduling, and distribution. At roughly six hours per piece, that was twenty-four hours a week just on content. I liked the work. I did not like the repetition.

So I started automating pieces of it. Not all at once — that is the mistake I see most people make. I automated one step at a time, measured whether quality dropped, and only moved to the next step once the previous one ran clean for thirty days. After about four months I had roughly eighty percent of the workflow running without my hands on it. The remaining twenty percent is the part that matters most, and I will get to why that is.

## What "content automation" actually means (and doesn't)

The phrase gets used to mean everything from "I have ChatGPT write my blog posts" to "I have Zapier move a file from one folder to another." Those are not the same thing, and treating them as the same is how people end up publishing garbage.

In my setup, automation handles logistics, not judgment. It moves data between tools, enforces a checklist, generates first drafts from a structured brief, and publishes on a schedule. It does not decide what to write about, what angle to take, whether a claim is true, or whether the piece is worth publishing. Those four decisions stay with me. I spend about ninety minutes per piece now instead of six hours, and the ninety minutes is almost entirely reading and deciding.

## The stack I actually use

I am not going to pretend this is the only way to do it. It is the way that worked for me after testing roughly a dozen tools. Here is the current setup:

- **Notion** as the content database. Every piece has a row with a title, target keyword, search intent, word-count target, outline, and status field. Status moves through: Idea → Briefed → Drafted → Edited → Scheduled → Published.
- **Perplexity** for keyword research and SERP analysis. I pull the top ten results for a query, extract the headings each one uses, and identify gaps. This takes me about ten minutes per piece instead of forty-five.
- **Claude** for first drafts. I feed it the brief, the outline, the gap analysis, and a style guide that is about four hundred words long describing my voice, banned phrases, and formatting rules. It returns a draft in roughly thirty seconds. The draft is usually sixty to seventy percent usable.
- **Grammarly** for grammar and clarity pass. I run the draft through it, accept roughly half the suggestions, and reject the rest.
- **WordPress** with **WP Crontrol** for scheduling and **Yoast** for on-page SEO checks. I paste the final draft, fill in metadata, and schedule.
- **Buffer** for social distribution. A Zapier connection watches the WordPress RSS feed and creates a Buffer draft with the title, URL, and a pre-written social snippet template. I review and approve before it posts.

Total monthly cost: about $70. Total time saved per week: roughly twenty hours.

## The step-by-step process

Here is the exact flow for one piece, using a real example.

**Monday — Brief.** I pick a topic from the Notion backlog. I spend ten minutes in Perplexity checking whether the keyword still has viable search volume and whether the existing results are weak enough to beat. If both check out, I write a brief in Notion: title, target keyword, search intent in one sentence, word count target, and a five-to-seven-point outline. This takes fifteen minutes.

**Tuesday — Draft.** I copy the brief and the style guide into Claude with this prompt structure: "Write a [word count] word article following this outline. Match the voice described in the style guide. Use the gap analysis to cover points competitors missed. Do not add an introduction that restates the title." The draft comes back in thirty seconds. I read it top to bottom, mark sections that need rewriting, and spend twenty minutes fixing them. Total: twenty-five minutes.

**Wednesday — Edit and format.** Grammarly pass: five minutes. Paste into WordPress: five minutes. Fill in Yoast fields, set featured image, add internal links (I keep a spreadsheet of published URLs by topic cluster so this takes about three minutes), and schedule. Total: fifteen minutes.

**Thursday — Distribution.** Buffer draft appears in my queue. I tweak the social copy and approve. Five minutes.

Total: about sixty minutes of my time across four days. The other work — drafting, scheduling, social posting — happens without me.

## What broke first

Two things, in order.

The first was the style guide. My initial version was about fifty words: "Write in a conversational tone. Use first person. Be specific." That produced drafts that sounded like a generic blog post wearing my name. I rewrote it to four hundred words with specific banned phrases, a target sentence length, examples of how I open and close articles, and a list of contractions I use. Quality jumped immediately. If you only fix one thing in your automation setup, fix the style guide.

The second was fact-checking. Claude confidently invented a statistic in my third automated draft — a "study" that did not exist, with a percentage that sounded plausible. I caught it because I read every draft. If I had been publishing drafts unreviewed, that fabricated stat would have gone live. This is the single biggest risk in content automation, and it is not a tool problem. It is a process problem. The fix is simple: I added a checklist item in Notion that says "Verify every number, name, and study." It takes about two minutes per piece. I have caught four fabricated facts since adding it. Four.

## The honest limitation

Automation saved me twenty hours a week, but it did not make my content better. It made it faster. The pieces that perform best on my sites are still the ones where I ignored the outline midway through and wrote something unexpected. Automation rewards consistency, and consistency and originality are in tension. My automated pieces are solid, reliable, and findable. They are rarely the ones people email me about.

So the trade-off is this:
