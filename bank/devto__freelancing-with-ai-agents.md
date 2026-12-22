# Freelancing with AI agents

# Freelancing With AI Agents: What Actually Changed in My Workflow

I've been freelancing for six years, mostly in the unglamorous middle of the market: data extraction, cleanup, small automations, and the occasional internal tool. Nothing that makes a good conference talk. The kind of work where a client says, "I need these 800 product pages in a spreadsheet by Friday," and you figure out the rest.

AI agents changed how I deliver that work. Not by replacing the thinking, but by moving the boring 70% off my plate and forcing me to be better at the 30% that matters.

Here is the concrete version.

## The job, before and after

A typical engagement: scrape a competitor's catalog (500–1,500 pages), normalize prices, categories, and availability, deliver a clean CSV plus a short README. Rate: roughly $400 fixed.

Before agents, that was 4 to 6 hours of me writing selectors, debugging pagination, and babysitting a script. Effective rate: about $70–$100/hour, and most of it was tedium.

With an agent in the loop, the same job takes 45 to 90 minutes. I'm not typing faster. I'm reviewing instead of typing. Effective rate climbed to roughly $250–$500/hour on those gigs, and I can take three instead of one per day without burning out.

The agent does not know the client's site. It does not know what "clean" means for this brief. It generates a draft I then have to judge. That judgment is the actual job now.

## The workflow I actually use

I'll describe it on a scraping-and-cleanup job, since that's the most common thing I sell.

**1. Read the brief twice and write acceptance criteria before touching a tool.**

I write down: target domains, fields required, row count estimate, handling for missing fields, output format, and what "done" looks like. This takes ten minutes and saves an hour. Agents amplify ambiguity. If the spec is vague, the agent produces a plausible-looking mess faster than I could have.

**2. Let the agent draft the scraper in a sandbox.**

I use a terminal-based coding agent (Claude Code is the one I reach for most; Cursor and Aider do the same job for others). I give it the brief, a sample URL, and constraints: respect robots.txt, cap at 2 requests/second, checkpoint progress to disk every 50 pages, and write nothing outside the project folder.

The first draft is never the final. It is a starting point that gets me to "something runs" in five minutes instead of forty.

**3. Inspect, don't trust.**

I open the generated code and check four things every time: selectors (did it guess a class that changes per page?), pagination logic (does it stop correctly?), rate limiting (is it actually throttled?), and error handling (does a single bad page kill the run?). I've caught agents writing `time.sleep(0.1)` and calling it "polite." That becomes 0.5 minimum on my machine.

**4. Run on 20 pages first.**

Small batch, then eyeball the output. This is where I find the weirdness: a price field that sometimes contains "from $X", a category that is nested three levels deep, a product with no image. I feed those back to the agent as concrete examples and ask for targeted fixes, not a rewrite.

**5. Full run with checkpointing.**

The agent's job here is mostly wiring: resume from the last good page, log failures, retry with backoff. I watch the first few hundred rows scroll by and then go make coffee. If it crashes, I have state on disk and a log to read.

**6. Validate like a paranoid person.**

This is the part I never delegate. Row count vs. estimate. Null rates per column. Duplicate IDs. Price sanity (any $0.00 or $999,999?). A quick statistical summary. I've caught three bad deliveries this way that the agent's own "tests" passed, because the agent tested its code, not the data.

**7. Deliver with a README and the script.**

Clients don't just want the CSV. They want to know they can reproduce it next quarter. I include the script, the parameters, and a one-paragraph note on what to watch for (site redesigns, new categories, rate limits). This is what justifies the fixed price and gets me repeat work.

## Pricing: faster
