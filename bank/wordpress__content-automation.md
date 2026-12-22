# Content automation

# The Content Automation Stack I Actually Use (And Where It Breaks)

I publish across four channels with roughly twelve hours of writing time per week. That math doesn't work unless most of the logistics happen without me. Over the last two years I've settled on a small stack of automations that handle about seventy percent of the distribution work. The remaining thirty percent — the actual writing and editing — still has to be human.

Here's the pipeline, in the order content flows through it.

## 1. Drafting: templated skeletons, not blank pages

I keep seven post templates in a folder, each a markdown file with front matter already filled in: title pattern, category, tags, featured image placeholder, and a skeleton outline with heading structure. When I start a post, I duplicate the closest template rather than opening a blank document. This saves roughly fifteen minutes per post because the metadata decisions are already made. I type the body from scratch — I don't automate generation — but the container is always ready.

## 2. Scheduling: one calendar, one source of truth

Everything goes through a single editorial calendar. I've tried spreading across three tools and it always collapsed within a month. Mine is a simple spreadsheet: columns for publish date, channel, status, URL, and repurpose flags. A Zapier trigger watches the status column; when it flips to "ready," the post is queued to the CMS via its API. I publish two long posts per week and one short update. That cadence is the most my audience tolerates without unsubscribes climbing.

## 3. Repurposing: the rule of three

Every long post becomes three derivative pieces, no more. One becomes a short-form thread on the platform where my audience is most active. One becomes a newsletter section. One becomes a short video script. I do not attempt to spin every post into ten formats — that produces thin content and burns out the writer. The three derivatives are outlined during the original drafting session, not invented afterward. This is the single biggest time saver in the whole system: roughly three hours saved per post.

## 4. Distribution: queued, not real-time

Social distribution runs through a scheduler set to post at fixed times each day — morning, midday, evening in the audience's primary timezone. I do not post in real time except for replies. Batched queueing means I can load a week of social content in forty-five minutes on Monday. The scheduler also pulls the featured image and first paragraph automatically, so I only write a custom hook line.

## 5. Analytics feedback: weekly, not daily

I check analytics once per week, same day, same time. Daily checking is a trap — it encourages reacting to noise. The weekly review looks at three numbers: click-through rate on the newsletter, average read time on long posts, and which repurposed format drove the most traffic back. Those three numbers decide the next week's template choice and topic angle.

## The honest limitation

Automation handles logistics beautifully and writing not at all. I've tried every AI drafting tool available and none of them produce something I'd publish under my name without a full rewrite — at which point I've spent more time than writing from scratch. The system above assumes the writing itself remains manual. If you automate the prose, you will get volume and lose the voice that made the audience show up in the first place. The trade-off is real: this stack gives me back roughly eight hours per week, but only because I refuse to automate the part that actually matters.

Start with the calendar and the templates. Add repurposing second. Distribution third. Analytics last. Trying to build all four at once is how automation projects die before they ship.
