# AI workflows

# How I Turn a Raw Idea Into a Published Article in 90 Minutes

I publish twice a week, and my time budget for one article is 90 minutes from blank page to scheduled post. AI does not replace my judgment, but it removes the slow parts: collecting sources, expanding an outline, and producing a rough first draft. The final 20 minutes are still mine, because that is where the piece becomes readable instead of merely complete.

My current stack is simple: Perplexity Pro for source discovery, ChatGPT for outlining, Claude for drafting, Grammarly for mechanical cleanup, and a Notion checklist for publishing. I do not let any one tool touch the final version without my review.

## The 90-minute pipeline

### 1. Research and source pack — 15 minutes

I start with one sentence describing the article's promise. Then I ask Perplexity for 8 to 10 sources, but I only keep the 3 to 5 that have original data, firsthand examples, or a clear method. I open each source in a tab and save a one-line note with the claim and the reason it matters.

I do not ask AI to summarize everything. Summaries flatten nuance. Instead, I collect two or three specific numbers I can verify, such as "email open rates dropped from 28% to 19%" or "the workflow saved 4.2 hours per week." If a number cannot be traced to a named source, it does not go into the article.

### 2. Outline — 20 minutes

I paste my notes into ChatGPT with this prompt:

```text
You are an editor. Turn these notes into an article outline for a practitioner audience.
Rules:
- 6 to 8 H2 sections
- One concrete example per section
- No generic advice
- Mark any claim that needs verification as [VERIFY]
- Target length: 1,200 to 1,500 words
```

I reject the first outline about half the time. The failure mode is predictable: it produces sections like "The Future of AI Workflows" or "Why This Matters." I force it to name the reader's problem, the method, the example, and the failure case. Once the outline has a real sequence, I stop prompting and move on.

### 3. Draft — 35 minutes

I copy the outline into Claude and ask for a draft in chunks, one section at a time. Drafting everything at once produces a smooth but empty article. Chunking forces the model to handle one idea with enough specificity.

My prompt for each section is short:

```text
Write 180 to 260 words for this section.
Use the supplied notes.
Include one specific number or tool.
Avoid adjectives that praise the method.
End with a limitation or trade-off.
```

I read each chunk as it arrives. If a paragraph contains a claim I did not supply, I delete it immediately. This is the fastest way to prevent hallucinated authority from surviving into the final piece.

### 4. Human edit — 10 minutes

I read the full draft once out loud. I cut about 15%, especially transition sentences, repeated definitions, and conclusions that merely restate the introduction. I also check every [VERIFY] tag against the original source.

This is the step I never skip. AI can produce a competent draft in minutes, but competence is not the same as trust. A single invented statistic can make an otherwise useful article worthless.

### 5. Publish — 10 minutes

I paste the final text into the CMS, add one original image or screenshot, and fill the title, slug, excerpt, and internal links. I use a Notion checklist with seven items: headline, excerpt, slug, image, links, proofread, and schedule. The checklist takes less than a minute and prevents the small publishing errors that make an article look unfinished.

## The prompt I rely on most

This is the prompt I use for the outline stage, with the variables filled in:

```text
Audience: [who reads this]
Problem: [the exact bottleneck]
Goal: [what the reader should be able to do after reading]
Constraints: [word count, tone, must-include tools]
Source notes: [paste notes]
```

The constraint line matters more than people think. Without it, the model drifts toward general advice. With it, the outline becomes a plan I can actually execute.

## What AI still gets wrong

The biggest weakness is false confidence. The draft can sound certain about a statistic, a feature, or a workflow that is partially true but missing context. It also tends to make every section equally weighted, even when one step deserves most of the attention.

My fix is procedural, not philosophical: I require one concrete example per section, mark every uncertain claim, and read the draft aloud before publishing. That combination catches most problems without turning editing into a second full-time job.

## The trade-off I accept

AI makes me faster, but it can make my writing smoother in the wrong way
