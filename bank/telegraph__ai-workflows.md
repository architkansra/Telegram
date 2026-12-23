# AI workflows

# The AI Workflow That Saves Me Six Hours a Week — And the One That Cost Me Three

I have built roughly forty AI workflows over the past couple of years. About twelve of them still run daily. The rest I killed, quietly, after they ate more time than they returned. The gap between those two groups is not talent or budget. It is whether I bothered to write down the failure mode before I started.

## The workflow that actually works

My highest-ROI setup is boring, and that is the point. Every Monday morning, an automated job pulls the previous week's support tickets from Zendesk, groups them by product area using a classification prompt, and writes a one-page summary into a Notion database. The summary lists the top three recurring issues, the affected user count, and one suggested fix per issue. My engineering lead reads it before standup. Total human time: four minutes of review. Total compute cost: about eleven cents per run.

Here is the exact chain, because vague descriptions of workflows are useless:

1. **Trigger:** Zapier fires at 06:00 local time on Mondays, pulling tickets created in the last 168 hours.
2. **Filter:** A Python step drops tickets tagged "spam" or "duplicate," which removes roughly 18% of volume.
3. **Classify:** The remaining tickets go to Claude (Sonnet) with a prompt that forces JSON output: `{"area": "billing|onboarding|integrations|other", "summary": "...", "severity": 1-3}`. Forced JSON matters. Free-text summaries varied wildly in length and made the Notion page unreadable.
4. **Aggregate:** A small script counts per-area totals and picks the top three by frequency, breaking ties by severity.
5. **Write:** A second Claude call turns the aggregate into a 120-word brief. I cap it at 120 words because anything longer does not get read.
6. **Publish:** Notion API writes the page to a database my lead has bookmarked.

The reason this one stuck is that every failure mode is visible. If the classifier mislabels a ticket, it shows up as a wrong category in the summary, and my lead corrects it in ten seconds. The error is cheap to spot and cheap to fix. That property — cheap detection, cheap correction — is the single thing I now require before building anything new.

## The workflow that failed

I also built an automated content pipeline. It pulled keyword lists, generated article drafts, ran them through a plagiarism checker, and scheduled them to a CMS. On paper it saved twelve hours a week. In practice it cost me three.

The problem was detection cost. A bad keyword choice did not fail loudly. It produced a plausible, grammatically fine article that ranked for nothing and converted no one. I only noticed after six weeks, when I audited organic traffic and found a flatline. The workflow had been quietly publishing mediocrity at speed. Fixing it meant rewriting the prompts, re-auditing every published piece, and pulling half of them. The "savings" evaporated.

## The trade-off I now accept

Fast, cheap AI output is only valuable when the cost of a mistake is low and the feedback loop is short. My support-ticket summary is checked by a human who already knows the product, so errors die in thirty seconds. My content pipeline had no human in the loop until the damage was done. I could have added an editor, but that would have eliminated most of the time savings, which defeats the purpose.

So I have a rule now: before I build, I write one sentence — "If this is wrong, who notices, and how fast?" If the answer is "nobody, for weeks," I do not automate it. I either keep a human in the loop at the step where errors are cheapest to catch, or I do not build it at all.

## What I would do differently starting over

I would keep a running log of every workflow's actual hours saved, measured rather than estimated. My estimates were off by 40–60% in both directions. The support summary I initially guessed saved two hours; measured, it saves six. The content pipeline I guessed saved twelve; measured, it cost three. Without measurement, I would have kept building the wrong things.

I would also standardize on one model for classification tasks and one for generation. Switching models mid-project to chase a benchmark introduced subtle output-format changes that broke downstream parsers. Consistency beats marginal quality gains.

## The honest bottom line

AI workflows are not a technology problem. They are a measurement problem wearing technology's clothes. The ones that survived in my stack are the ones where I could answer "what does failure look like, and who sees it?" in a single sentence. The ones I killed were the ones where I could not.
