# AI earning systems

# The AI Earning System I Built on $40 a Month (And the One Part That Still Breaks)

I spent six months treating AI like a vending machine—prompt, output, paste, done. It earned nothing. The shift happened when I stopped asking models to *create* and started using them to *route*: classify, extract, draft, and hand off. That's the entire system now.

Here's the stack.

**Layer 1: Ingestion.** I run a small Python script that pulls RSS feeds and public JSON endpoints from three categories—job boards, freelance marketplaces, and content platforms that publish open calls. About 200 items a day. I don't scrape behind logins. I don't need to.

**Layer 2: Classification.** Each item goes to a cheap model (I use a 3-billion-parameter local model via Ollama, roughly $0 to run) with one job: tag it as *earning-relevant* or *noise*. That's it. No generation. Just a yes/no with a confidence score. This alone cut my manual review from 2 hours to 11 minutes a day.

**Layer 3: Extraction.** Items that pass go to a mid-tier model via API. I extract five fields: budget, deadline, deliverable type, contact path, and a one-line summary. I force JSON output with a schema. If it fails schema validation, it retries once, then lands in a dead-letter folder for me to look at weekly. Failure rate: about 7%.

**Layer 4: Drafting.** Only here does a model write. And it doesn't write final anything—it writes *first drafts* of proposals, replies, or content outlines, each anchored to the extracted fields. I review and send. A model that writes cold outreach without grounding data produces hallucinated pricing and embarrassing specifics. Grounding is the difference.

**Layer 5: Logging.** Every action writes to a SQLite table: item, model used, tokens, cost, outcome. I review outcomes monthly. If a category underperforms, I kill it. Last quarter I killed two: job board scraping (too competitive, too late) and generic blog drafting (oversupplied, low margin).

**The numbers.** Monthly API cost: $40. Time: 45 minutes a day, mostly review. Revenue: variable, but the system is profitable in months where I actually send the drafts. The bottleneck is never the AI. It's me clicking send.

**The honest limitation.** The system assumes the platforms you're pulling from keep their formats stable. They don't. A job board changed its JSON structure in March, silently, and I lost two weeks of leads before I noticed. I now run a nightly schema-check that compares today's payload shape to yesterday's. It's ugly and it's the most valuable 30 lines of code I've written.

Build the boring parts first. The flashy part—the model—is 10% of the work. The other 90% is plumbing, validation, and noticing when things break.
