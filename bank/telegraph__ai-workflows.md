# AI workflows

# How I Built an AI Research Workflow That Cut My Writing Time in Half

I used to lose three to four hours on every long-form piece before a single word of the actual draft existed. The time went to tab-hoarding: twenty browser tabs open, half of them abandoned, notes scattered across three different apps, and a vague feeling that I had missed the one source that would have made the piece sharper. The writing itself was never the bottleneck. The research was.

What changed was not a single tool. It was the order in which I did things, and the rule that nothing gets read deeply until a machine has sorted it first.

Here is the workflow I run now, start to finish.

## Step 1: Define the question before touching a search bar

Before opening anything, I write one sentence: "This piece needs to answer X for someone who already knows Y." That constraint does more work than any prompt. If I cannot fill in both halves, the topic is not ready to research and I move on.

## Step 2: Bulk collection with a search API

I use a search API (I have settled on Serper, but Tavily and Brave Search API do the same job) to pull the top forty results for three to five phrasings of the question. I do not read any of them at this stage. The output is a JSON file of URLs, titles, and snippets. Forty results sounds like a lot, but the point is coverage, not depth. I would rather have forty shallow signals than four deep ones I stumbled into by accident.

## Step 3: Triage with a cheap model

I pass the snippets and titles through a small, fast model — Claude Haiku or GPT-4o-mini — with a prompt that asks it to sort each result into one of four buckets: "directly answers the question," "adjacent but useful," "contradicts my assumed angle," or "noise." This takes about thirty seconds and costs pennies. The bucket that matters most is the third one. Finding the contradiction early is worth more than finding ten confirming sources late.

## Step 4: Deep read only the survivors

After triage I usually have six to nine URLs left. Those get fetched in full, cleaned to plain text, and handed to a stronger model for extraction. My prompt asks for three things per source: the specific claim, the evidence behind it, and the one caveat the author themselves admitted. That third field is gold. Most writers bury their own limitations in paragraph nine, and a model reading the whole text will surface them when a human skimming would not.

## Step 5: Build a one-page brief

I ask the model to merge the extracted notes into a single page: the question, the best-supported answer, the strongest counter-argument, and the two or three numbers I am most confident in. This page becomes the only thing I look at while drafting. If a fact is not on it, it does not go in the piece. This rule has saved me from the "one more source" spiral more than any other part of the workflow.

## Step 6: Draft with the brief, not the sources

The draft prompt gets the brief and a description of the reader. It does not get the raw sources. This matters. Handing a model forty tabs of context produces a hedged, committee-sounding essay. Handing it one page of distilled signal produces something I can actually edit.

## The honest limitation

The workflow has a real weakness and I hit it about once a month. When the topic is genuinely novel — something with few indexed sources, or a niche where the best thinking lives in forums and PDFs rather than clean web pages — the triage step misfires. The cheap model confidently sorts noise into "directly answers" because the snippets are vague and the titles are misleading. I have published one piece where the foundation was two sources that turned out to be repeating each other, and I did not catch it until a reader pointed it out. The fix I landed on is simple and unglamorous: for any topic with fewer than twenty strong search results, I skip triage and read the top ten by hand. Automation helps most where there is abundance. Where there is scarcity, the machine's confidence is a liability, and my own judgment is cheaper than its mistakes.

The net effect on my calendar: research that used to eat a morning now takes about forty minutes, and the drafts that come out of it need less revision because the brief forced the thinking to happen before the writing did. That is the part I did not expect. The AI did not make me faster at typing. It made me slower at starting, which turned out to be the thing I needed.
