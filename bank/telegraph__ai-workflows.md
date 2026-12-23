# AI workflows

# How I Run a One-Person Content Pipeline With AI (And Where It Still Breaks)

I run a small content operation alone: roughly three long-form pieces and a dozen short posts a week, plus a newsletter. For two years I tried to do it with a stack of tabs and willpower. Now I use AI as the connective tissue between stages, not as the writer. That distinction is the whole game. Here is the actual workflow, with numbers and tools, and the one place it reliably lets me down.

## The Shape of the Pipeline

My work moves through five stages: idea, outline, draft, edit, distribute. AI touches all five, but never the same way twice. I keep a single Notion database as the spine. Every idea is a card with five fields: source, angle, format, target platform, and status. Statuses are simple: Raw, Shaped, Drafted, Edited, Scheduled. Nothing fancy. The database is the source of truth; the AI tools are workers I call into specific stages.

## Stage One: Idea Capture (Human-Led, AI-Assisted)

I do not ask AI to invent ideas. I ask it to sharpen ones I already have. During the week I jot raw thoughts in a notes app — phrases, screenshots, questions I get asked twice. On a fixed weekly slot I paste 10–15 of these into Claude with a short prompt: "For each idea below, give me one sharper angle, one counter-angle a reader might object to, and one concrete example I could use. Keep each to two lines."

That takes about 12 minutes for the batch. I then spend another 20 minutes killing half of them. The AI never decides what to write; it expands the surface area so I can choose. Typical yield: 15 raw ideas become 7 shaped cards. The ones that survive are the ones where I can immediately picture the opening line.

## Stage Two: Outline

For the long-form pieces, I write the outline myself in 10 minutes, then hand it to AI for stress-testing. I paste it and ask: "Which section is doing the least work? What's missing that a skeptical reader would ask? List three questions this outline fails to answer." Then I rewrite.

A concrete example: last month's piece on pricing had a section I titled "Why Hourly Billing Fails." The AI pointed out I had no section on when hourly billing is fine, which made the whole argument feel like a strawman. I added 200 words. That is the highest-value use of AI in my week — not generation, but adversarial review. It costs me about 5 minutes per piece.

## Stage Three: Draft (Where I Am Careful)

Here is where most people lose the voice. I do not let AI write the draft and then "edit" it. The result is always flat, because the model defaults to the most probable sentence, and the most probable sentence is never yours.

Instead, I write the first 300 words myself. That is usually the hook, the first example, and the thesis. Then I paste those 300 words plus the outline into Claude and ask it to continue in the same voice, one section at a time, with the instruction: "Match the rhythm and word choice of the opening. Do not add transitions like 'Furthermore' or 'In conclusion.' Do not summarize." I read each generated section immediately, rewrite the weak lines, and move on.

Output: a 1,500-word draft in roughly 45 minutes instead of 90. But — and this matters — the time savings are in connective tissue, not in thinking. Every idea, example, and claim is still mine. The AI handles the glue.

## Stage Four: Editing

I run two passes. First, a structural pass by eye: cut the first paragraph (usually throat-clearing), check that each section earns its place, verify the ending is not a summary. Second, a sentence pass with AI. I paste the full draft and ask for exactly this: "Flag sentences over 30 words. Flag repeated openers. Flag any claim without a number or example. Do not rewrite anything." The output is a list of locations, not prose. I fix them myself. This takes about 20 minutes and catches roughly 8–12 issues per piece.

I also keep a personal style document — a plain text file of phrases I overuse, constructions I dislike, and my preferred spellings. I paste it into the prompt context once per session. It is 400 words. That small file does more for voice consistency than any elaborate prompt.

## Stage Five: Distribution

This is where I save the most time. One long-form piece becomes: a newsletter intro (150 words), three short posts (one per platform), and a thread of 6–8 posts. I paste the finished article into Claude with a single prompt that includes platform, character limits, and format rules: "Newsletter intro: 150 words max, one hook, link placeholder. LinkedIn: 1,200 characters, no hashtags, one question at the end. X thread: 8 posts, each under 280 characters, numbered, first post must stand alone." I generate all variants in one call, then spend 10 minutes adjusting tone per platform. Total: 15 minutes versus 45 manually.

## The Honest Limitation

Here is where the system breaks: research. AI is confidently wrong about specifics — dates of events, exact statistics, version numbers, who said what. In my niche, a wrong number destroys credibility, and the error is usually plausible enough that I will not catch it on a skim. So I have a hard rule: every statistic, quote, and named fact gets verified against a primary source before publishing, even when I think I remember it. That costs me 20–30 minutes per piece and it is non-negotiable. I have tried automating verification with search tools and the results are worse than useless — they surface plausible-looking junk with the same confidence.

The trade-off, then, is real: I save roughly three hours a week on connective tissue and formatting, but I spend an extra hour on verification and voice-checking that I would not need if I wrote slower and researched as I went. Net win of about two hours, plus better consistency. But if your topic is one where the model has strong training data and low stakes for small errors, the ratio flips and you save much more. Mine is not that topic, so I live with the verification tax.

## What I Would Tell Someone Starting

Pick one stage, not five. Most people try to automate the whole pipeline in week one and end up with content that sounds like nobody. Start with distribution — it has the clearest rules, the lowest voice risk, and the fastest payoff. Add the adversarial outline review second. Leave
