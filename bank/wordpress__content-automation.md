# Content automation

# The Content Automation Stack I Actually Use (And Where It Breaks)

I run a content operation that publishes roughly forty pieces a month across a blog, an email newsletter, and two social channels. Doing that by hand would eat about thirty hours a week. With automation, it eats about six. The gap isn't magic — it's a boring, carefully maintained pipeline of small, dumb steps that each do one thing well. Here's exactly what's in it and where it still bites me.

## The pipeline, in order

**1. Ideation queue (Airtable).** I keep a single table with columns for topic, angle, target keyword, source links, and status. Every idea goes in here first, regardless of where it came from. Nothing gets written until it has a row. This sounds trivial but it's the step most people skip, and it's why their "automation" produces random content with no internal logic.

**2. Brief generation (Make + a prompt template).** When a row moves to "ready," a Make scenario fires. It pulls the row data, drops it into a fixed prompt template I wrote myself, and sends it to an LLM API. The output is a structured brief: H2 outline, three key points per section, suggested internal links, and a word-count target. Not a draft — a brief. I want the model to organize thinking, not write prose.

**3. Drafting (manual, with AI assistance).** Here's where I refuse to fully automate. I take the brief and write the actual piece myself, using the model only for specific sub-tasks: expanding a technical explanation I've outlined in two sentences, generating a comparison table from data I provide, or producing a first pass at a meta description. The voice has to be mine, and full automation makes everything sound like everyone else's content.

**4. Editing pass (Grammarly + a custom checklist).** Automated grammar check, then a manual checklist: Are there concrete numbers? Is every claim supported? Did I remove hedging language? Does the opening avoid generic phrasing? The checklist takes about four minutes per piece.

**5. Publishing and distribution (Make again).** Once published, a scenario pushes the URL to a Buffer queue for social, appends a row to my newsletter draft sheet, and pings a Slack channel. The newsletter still gets a human-written intro paragraph — automation handles the list of links, not the framing.

**6. Performance logging.** A weekly Make run pulls analytics for each published URL and writes traffic, time-on-page, and conversion data back into the Airtable row. Over time this becomes the dataset that tells me which topics actually earn.

## The honest limitation

The trade-off nobody advertises: **automation amplifies whatever you feed it.** Feed it good ideas and tight processes, and it scales competence. Feed it vague ideas and sloppy prompts, and it scales garbage faster than you could ever produce by hand. I learned this the hard way during my first month, when I automated drafting end to end and published eleven articles that were technically coherent and completely forgettable. I pulled six of them within a month.

The second, subtler cost is maintenance. Every API change, every tool pricing update, every new platform requirement means the pipeline needs attention. Budget roughly two hours a month just keeping the machinery running — not writing, not publishing, just keeping the integration layer alive.

## What I'd tell someone starting out

Start with step 1 and step 5 only. Get your idea capture and your distribution working. That alone saves about four hours a week with zero quality risk. Add drafting assistance only after you've published at least fifty pieces by hand and know your own voice cold. Automate last, not first.

The system isn't a substitute for judgment. It's a way to spend your judgment on the parts that matter.
