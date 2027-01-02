# Content automation

# I Automated 80% of My Content Pipeline — Here's What Actually Survived

Three years ago I was writing every post by hand. Now roughly twelve pieces go out each week across two sites and a newsletter, and I spend about four hours total on them. The rest is automated. This is the exact pipeline that stuck after I threw away two earlier versions that collapsed under their own complexity.

## The shape of the pipeline

My current setup has five stages, each connected with Make (Integromat), though Zapier or n8n would work identically:

1. **Idea capture** — a Google Sheet with a column for source URL, target keyword, and intended angle. I add rows whenever I find something worth covering. No automation here; this is the one step I refuse to delegate.
2. **Brief generation** — Make pulls a row, sends the keyword and angle to an AI model via API with a fixed prompt template. The output is a 400-word structured brief: H2s, key points per section, suggested internal links, and a meta description draft.
3. **First draft** — the brief goes back through the same API call with a different system prompt. Model writes a full draft. I use a temperature of 0.4 and a max token limit of 1,800.
4. **Human edit pass** — the draft lands in a WordPress draft post. I rewrite the intro, cut filler, add one personal anecdote, and verify every claim and link.
5. **Schedule and distribute** — Make schedules the post for a set slot, pushes the title to Buffer for social, and logs the URL in my tracking sheet.

## The prompt templates I actually use

The brief prompt is the more important of the two. Mine looks like this:

```
You are an editor. Given keyword: {keyword}, angle: {angle}.
Return a brief with:
- 5-7 H2 headings
- 2-3 bullet points under each
- One internal link suggestion per section
- A 155-character meta description
No intro or outro text. Output only the brief.
```

The draft prompt is simpler and references the brief:

```
Write a 1,200-1,500 word post from this brief.
Tone: practical, first person, specific numbers.
No generic openings. No "in conclusion".
Brief: {brief}
```

Temperature 0.4 keeps it from drifting into vague territory. Higher values produced posts that sounded confident and were wrong.

## What I cut from the first two versions

My first attempt had fourteen stages including automatic fact-checking, stock image selection, and comment-reply generation. It broke constantly. A single API timeout would cascade and leave half-finished drafts scattered across three tools.

The second attempt used a single mega-prompt that tried to do everything at once. Output was inconsistent and often ignored the keyword entirely.

The lesson: each stage does one thing, fails loudly, and waits for the next. Make's error-handling routes failed rows to a "needs manual look" tab instead of retrying forever.

## The numbers after six months

- 12 posts per week published
- Average 4 hours 15 minutes of my time weekly
- Cost: roughly $34/month in API calls plus $9 for Make's pro plan
- Organic traffic up 340% compared to the manual period
- Two posts have earned links from other sites; both were the ones where I spent the most time on the edit pass

## The honest limitation

Automation cannot fake lived experience. Posts where I skipped the personal anecdote in step four performed roughly 60% worse in time-on-page and earned zero backlinks. The model is excellent at structure and competent at explanation, but readers — and search engines — can tell when nobody has actually done the thing being described. I now treat the edit pass as non-negotiable and block calendar time for it the same way I would for a meeting.

If you try this, start with one stage, not five. Automate brief generation first, measure whether it saves time without hurting quality, and only then add the draft step. Building the whole machine before you trust any single gear is how I wasted my first month.
