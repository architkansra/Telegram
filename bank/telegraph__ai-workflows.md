# AI workflows

# The AI Workflow That Actually Earns Its Keep (And the Part I Still Do by Hand)

I have a graveyard of automations. Zapier zaps that fired into the void, Make scenarios that broke on the third run, agents that produced confident nonsense. The workflow below is the only one that survived longer than a month, and it survived precisely because it is dull, mechanical, and leaves the judgment to me.

Here is the whole thing, numbers included.

## What it does

It turns a firehose of industry reading into a short daily list of things worth writing about, plus a rough first draft of each. It does not publish anything on its own. It does not decide what is true. It compresses noise into a shortlist and hands me the pen.

## The pipeline

1. **Collect.** n8n (self-hosted on a $6/month VPS) pulls 42 RSS feeds, 6 YouTube channels I follow, and 3 subreddits every six hours. Total incoming volume: roughly 300–400 items per day.
2. **Dedupe.** Each item's URL is hashed and checked against a Postgres table. Already-seen items are dropped. This alone cut my processing cost by about 60%, because feeds re-publish old posts constantly.
3. **Transcribe.** YouTube items go through the Whisper API at $0.006 per minute. Average video in my niche is 11 minutes, so about $0.07 per video.
4. **Summarize.** Each surviving item goes to Claude Sonnet with a fixed 340-token prompt that asks for: a three-sentence summary, the single strongest claim, and the one thing the author got wrong or hedged on. Output capped at 180 tokens.
5. **Score.** A second call scores relevance to my beat on a 1–10 scale, returning JSON: `{"score": 7, "reason": "..."}`. I calibrated the rubric against 200 items I scored by hand first; the model now agrees with me roughly 81% of the time.
6. **Threshold.** Anything scoring 7 or higher gets a draft outline (five bullet points) and three headline options. Lower scores are archived but not drafted.
7. **Review.** n8n posts the shortlist to a Slack channel with links, scores, and the draft. I read it over coffee. Average review time: 45 minutes for a day that used to take me four hours of tab-hopping.
8. **Edit and ship.** I rewrite the draft by hand. Always. The AI outline is a skeleton; the voice is mine.

## The numbers

- Items in per day: 300–400
- Items that survive dedupe: ~120
- Items scoring 7+: 6–10
- Cost: ~$18/month in API calls, $6/month for the VPS, $0 for n8n (self-hosted)
- Time spent by me: ~45 minutes/day, down from ~4 hours
- Draft-to-published ratio: about 1 in 3 drafts makes it out the door

## The limitation I cannot engineer around

The scorer cannot detect sarcasm or irony. It once handed me a draft built on a satirical post that it rated a 9, and I nearly published a straight-faced rebuttal to a joke. I added a tone-check pass that flags hedges, scare quotes, and obvious absurdity, and that catches most cases. But I still read every source link before publishing. That is the one step I refuse to delegate, because the cost of being wrong once is higher than the time I save ten times.

## If you build this yourself

Start with the dedupe step before anything else.
