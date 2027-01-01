# Content automation

# How I Automate 80% of My Content Pipeline Without Losing the Human Element

I used to spend 15 hours a week just on content operations. Now it's closer to three. The difference isn't AI writing my posts—it's a system that handles everything *around* the writing.

Here's the actual setup.

## The Stack That Runs Itself

**Airtable** is the backbone. Every content idea, assignment, draft, review, and publish date lives in one base. I have 12 views filtered by status, platform, assignee, and due date. No spreadsheets, no Notion databases that drift out of sync.

**Make (formerly Integromat)** connects Airtable to everything else. When a record moves to "Approved," Make:
- Creates the WordPress draft with categories, tags, and featured image placeholder
- Pushes the meta description to Yoast via API
- Schedules the social variants in Buffer
- Notifies the designer in Slack with the exact specs
- Logs the publish date in a separate analytics base

Cost: $29/month for the Make plan. Saves roughly 6 hours weekly.

**Zapier** handles the lighter lifts—new Google Doc → Airtable record, form submissions → content briefs, webhook pings from the CMS. Another $19/month.

**Custom GPTs** (not ChatGPT proper) do the heavy lifting on repetitive writing tasks. I've trained three:
1. *Brief Expander* — turns a 50-word topic into a 400-word structured brief with H2s, target keywords, internal link opportunities, and a suggested CTA
2. *Meta Writer* — generates titles, descriptions, and social copy that actually match our voice guidelines
3. *Repurposer* — takes a published URL and outputs a LinkedIn carousel outline, a Twitter thread, and a newsletter blurb

These run via Make webhooks. Zero manual prompting after setup.

## The Workflow in Numbers

| Stage | Before Automation | After Automation |
|-------|-------------------|------------------|
| Brief creation | 45 min | 8 min (Brief Expander + human polish) |
| CMS entry | 12 min | 0 min (auto-created) |
| Social scheduling | 25 min | 3 min (review only) |
| Image requests | 15 min back-and-forth | 2 min (auto-specs to designer) |
| **Total per piece** | **~97 min** | **~13 min** |

We publish 22 pieces monthly across blog, LinkedIn, and newsletter. That's roughly 31 hours saved per month.

## Where the Human Stays

The system stops at "draft ready for review." Every piece gets read by me or my editor before it goes live. The Brief Expander misses nuance about 30% of the time—it'll suggest a beginner angle for an advanced audience, or miss a critical objection we need to address. The Meta Writer occasionally writes clickbait. The Repurposer hallucinates quotes.

I tried letting AI publish directly once. Lost two subscribers and got a reply calling out "generic AI fluff." Not worth it.

## The Honest Trade-off

**Setup took 40 hours over two weeks.** Debugging Make scenarios, training the GPTs on 50+ examples of our actual content, building the Airtable schema with 47 fields. If you publish four posts a month, this ROI doesn't exist. The break-even is roughly 12 pieces monthly.

Also: when Make breaks (happens maybe once a quarter), I lose half a day tracing webhook failures. No vendor support for custom scenarios.

## What I'd Build Next

A feedback loop. Published piece → GA4 data → Airtable → Brief Expander learns which structures actually convert. Currently that's a manual quarterly review. Automating it would close the system.

---

*Want the Airtable base template and Make blueprints? I've packaged them with setup videos at [link] — $147, one-time. Includes the exact GPT instructions I use.*
