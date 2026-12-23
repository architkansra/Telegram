# Content automation

# How I Automate Content Production Without Losing the Human Voice

Before building this pipeline, I spent fourteen hours a week moving drafts between tabs. That is down to about three. The change came from one rule: automation handles movement and formatting, humans handle judgment.

## The stack

Budget lands near $58 per month:

- Airtable as the content database (idea, status, owner, target channel)
- Make for glue logic between tools
- WordPress REST API for publishing
- Buffer for social scheduling
- OpenAI API for first-pass drafts and repurposing, invoked only from a structured brief

## The pipeline

1. **Idea capture.** A short form creates an Airtable row with five fields: working title, audience, single takeaway, source links, and priority. About two minutes per idea.
2. **Brief generation.** Make sends the row to the API using a fixed prompt template. It returns an outline plus three headline options, stored back in Airtable. I pick the headline; the API does not.
3. **Draft.** I write or heavily edit. When an AI draft is used, I rewrite the intro, the examples, and the conclusion. Average time drops from about three hours to forty-five minutes.
4. **Repurpose.** One long post becomes three LinkedIn posts, one email, and five short posts. Make pulls the final text from Airtable, transforms it with platform-specific prompts, and lands everything in Buffer as drafts. Nothing auto-publishes.
5. **Publish.** WordPress creates the draft through the API with categories and tags pulled from Airtable. I read once and hit publish manually.
6. **Log.** Engagement metrics are pulled into Airtable on a regular cadence so top performers are visible without manual copying.

## The numbers

One person ships a dozen pieces per cycle. The pipeline saves roughly nine hours per week. The error rate stays low because drafts never auto-publish; every public piece gets a human read.

## The honest limitation

Automation amplifies weak ideas. A vague brief produces polished vagueness at scale, faster than before. The fix is upstream: if the single-takeaway field is empty, the row does not move forward.

A second trade-off is maintenance. Make scenarios break when APIs change, and I budget about two hours per cycle for repairs. Costs also spike if token limits are loose, so each transformation is capped at 1500 tokens and calls are batched.

The goal was never removing humans. It was removing keystrokes so judgment gets more
