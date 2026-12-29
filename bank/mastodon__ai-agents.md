# AI agents

# What Actually Happened When I Started Using AI Agents in My Workflow

I resisted AI agents for months. The demos looked impressive but felt like party tricks. Then I needed to process 340 customer feedback responses into categorized action items, and I spent three hours on it manually before giving up and trying an agent setup.

Here's what I actually built and what happened.

## The Setup

I used a simple agent pipeline with three steps: classification, summarization, and routing. First, each response got tagged into one of six categories (billing, feature request, bug, onboarding friction, praise, other). Then each category got summarized into a one-paragraph digest. Finally, routing rules sent bug reports to a spreadsheet and feature requests to a backlog doc.

Total build time: about 45 minutes. I used a basic orchestration tool and a model with a 128k context window. The classification prompt was roughly 200 words with eight few-shot examples.

## What Worked

The agent handled 340 responses in under eight minutes. It correctly classified around 91% of them. The summaries were genuinely useful, not just regurgitated text. Two feature requests it surfaced ended up in our next sprint.

The routing saved me the most time. I wasn't copying and pasting anymore. I was reviewing.

## What Didn't Work

It hallucinated on 31 responses. Most were subtle: it invented a billing complaint that wasn't there, or assigned a feature request to the wrong team. I caught these during review, but review took 40 minutes. So my total time went from 3 hours to about 1 hour 25 minutes. Still worth it, but not the "AI does everything" fantasy.

The bigger problem: the agent had no memory across runs. Every batch started fresh. I had to re-explain my categories each time. I eventually wrote a persistent instruction file, which cut setup time from 15 minutes to 3.

## The Honest Trade-off

Agents are great at volume and mediocre at judgment. They will confidently produce wrong output and you won't always notice. The time savings are real, but they shift your work from doing to verifying. That's a good trade if your bottleneck is throughput. It's a bad trade if your bottleneck is trust.

I now use agents for first-pass processing and never for final decisions. That boundary has kept them useful for six months running.
