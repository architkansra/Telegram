# AI workflows

# The AI Workflow I Use to Ship a 1,800-Word Article in 80 Minutes

I used to treat AI like a faster search engine: ask a question, paste an answer, then spend an hour rewriting it into something that sounded like me. That saved almost no time. The workflow below is the one that finally stuck, and it is the difference between an article taking three hours and one taking 80 minutes.

The trick is not a better prompt. It is splitting the work into four stages where the machine does the mechanical part and I do the judgment part.

## The four stages

**1. Brief in 12 minutes.** I write a one-page brief in Notion before touching a model. It has five fields: reader, promise, three proof points, one personal example, and the angle I want to argue against. If I cannot fill those five fields, I do not have an article yet, and no model will fix that.

**2. Outline in 8 minutes.** I paste the brief into a long-context model and ask for a 7-section outline with a word budget per section. I reject the first outline about half the time. The usual problem is that it buries the strongest point in section six. I move that point to section two and delete one section entirely.

**3. Draft in 25 minutes.** I do not ask for the whole article at once. I request one section at a time, with a length range and a tone instruction: "350 to 450 words, plain language, no jargon, include one concrete example with numbers." I also add: "Mark anything you are unsure about with [CHECK]." That single instruction cuts my fact-checking time roughly in half.

**4. Human edit in 35 minutes.** This is where the article becomes mine. I read aloud, cut filler, replace vague nouns with specific ones, and verify every claim flagged with [CHECK]. I also add the one detail only I know: a client conversation, a mistake, a number from my own spreadsheet.

## The tool stack

- **Long-context model** for outlining and section drafting. I prefer one that can hold the full brief plus two previous sections without losing the thread.
- **A second model** for headlines and subhead alternatives. I ask for 15 options and keep two.
- **Notion** for briefs and a running list of angles I have already used.
- **Google Docs** for the final edit, because the comment and suggestion features make it easy to leave myself notes.
- **Grammarly** as a last pass for typos, not for style. If I let it rewrite sentences, the voice flattens.

## The prompt I reuse

> Write section [number] in 350 to 450 words. Audience: [reader]. Tone: plain and direct. Must include one example with a specific number. Do not invent statistics, quotes, or case studies. Mark uncertain claims with [CHECK]. End with a transition to the next section.

That is the whole prompt. The constraints do more work than clever wording.

## Where it breaks

The workflow fails on topics where I have no first-hand knowledge. If I am writing about a tool I have never opened, the model will produce plausible-sounding steps that are slightly wrong, and I will not catch them because I do not know better. For those pieces I either use the product for a week first or I interview someone who has. The honest trade-off is this: AI compresses the mechanical writing, but it cannot manufacture the judgment that comes from having done the thing. On a topic I know cold, the 80-minute version is as good as the three-hour version. On a topic I do not know, it is faster but worse, and I would rather publish nothing than publish something confident and wrong.

## My rules

- Never publish a section I have not read aloud.
- Every number gets a source or gets removed.
- If a paragraph sounds like a brochure, delete it.
- Keep one section where I say "I was wrong about this" or
