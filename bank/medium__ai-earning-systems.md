# AI earning systems

# How I Built a Small AI Earning System That Runs on Four Hours a Week

I spent about six months treating AI like a magic button. I'd ask it for ideas, get excited, then do nothing with them. The shift happened when I stopped asking it to *think* for me and started asking it to do the boring, repeatable parts of work I already understood. What follows is the actual system I run now — not a framework, not a course outline, just the plumbing.

## What the system actually is

Four pieces, wired together cheaply:

1. A research agent that surfaces topics worth writing about
2. A drafting agent that produces first drafts in my voice
3. A distribution agent that repurposes each piece into platform-native posts
4. A simple ledger that tracks what earned what

Total monthly cost: roughly $40 in API credits and one $12 newsletter tool. I spend about four hours a week on it, mostly editing and reviewing numbers. That's the honest headline before any detail.

## The research agent

I run a Python script that pulls questions from three places: Reddit threads in my niche, "People Also Ask" boxes via a SERP API, and YouTube comment sections on competitor videos. It dedupes them, clusters by intent, and outputs a ranked list of 20 topics every Sunday.

The ranking logic is dumb on purpose. I score each topic by:

- Search volume (approximate, from a free keyword tool)
- Competition (number of results for an exact-match phrase)
- A "frustration signal" — whether the question contains words like "why doesn't", "how do I actually", "stopped working"

Topics scoring high on frustration and low on competition win. This single filter eliminated maybe 80% of the garbage I used to write. If a topic doesn't have a frustrated person behind it, I skip it regardless of volume.

## The drafting agent

This is where most people break their system. They let the model write the whole piece and publish it. I don't. I use the model to write *sections* based on a skeleton I provide, and I force it to include specific things:

- One concrete number from my own experience
- One failure or mistake
- One step that contradicts conventional advice

My prompt template is roughly 400 words and includes a "voice sample" — three paragraphs of my actual writing pasted in. The model matches cadence better than it matches opinion, so I always rewrite the conclusions myself. I also run a banned-phrase check: if it uses "delve", "tapestry", "in today's fast-paced world", or "unlock", the draft gets regenerated.

First drafts come out at maybe 60% quality. Editing takes 20-30 minutes per piece. That's the trade-off. The agent saves me two hours of staring at a blank page; it does not save me from thinking.

## The distribution agent

One long-form piece becomes: a newsletter issue, three short-form posts for X, two for LinkedIn, and one script for a short video. I have a prompt chain that does this in about 90 seconds. Each platform version has its own rules baked in — X posts are under 240 characters with a hook in the first line, LinkedIn posts open with a single-sentence story, video scripts are 60-90 seconds with a visual cue per beat.

I schedule these manually rather than auto-posting. I tried auto-posting for a month and engagement dropped roughly 40%. The algorithm seems to reward the act of *being present* to reply to early comments, or maybe humans just smell automation. Either way, manual scheduling with a 15-minute engagement window after posting works better for me.

## The ledger

This is the least glamorous and most important part. A simple spreadsheet with columns: piece, platform, publish date, impressions, clicks, signups, revenue attributed, time spent. I review it every Sunday for 30 minutes.

Three things it taught me that I didn't expect:

- Long-form articles earn less per hour in the first month but compound for a year. Short posts earn fast and die fast.
- One topic in my niche consistently outperforms everything else by 4x. I would never have found it without the ledger because it contradicts what "everyone" says to write about.
- My worst-performing content took the most editing time. I now cut those pieces earlier.

## What it actually earns

I'm not going to give a number because it swings wildly and would be meaningless out of context. What I will say: the system covers its own costs within the first week of each month, and the rest is profit in the sense that my time input is capped at four hours. It is not a replacement for a job. It is a second income stream that doesn't eat my evenings.

## The limitation I want to be honest about

This system only works because I already knew the niche. I had written about it for two years, had an audience of a few hundred, and understood what frustrated them. If you're starting from zero in a topic you don't care about, the AI will happily produce confident-sounding garbage that nobody reads, and you won't be able to tell until you've wasted three months. The AI amplifies whatever foundation you bring. Mine happened to be shaky but real.

## If you want to copy this

Don't copy it. Build the ledger first — just track what you already do manually for two weeks. Then automate the single most boring repeating task. Then the next. The system I described took about ten iterations to get right, and each iteration was me removing something that didn't work rather than adding something clever.

Start with the spreadsheet. Everything else is optional.
