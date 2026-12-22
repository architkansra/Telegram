# Content automation

# How I Built a Content Automation System That Actually Publishes

I used to spend an evening drafting three posts, formatting images, and scheduling social updates. Now I spend about two hours a week checking a queue.

My system has four parts: idea capture, draft generation, review, and publishing. It is not fully autonomous. I keep a human gate before anything goes live.

## Idea capture

I use a simple Notion database with these fields:

- Topic
- Angle
- Audience
- Source link
- Priority
- Status

I add ten ideas in about fifteen minutes. Most come from reader questions, search queries I see in analytics, and gaps I notice in my own archive. The ideas that get drafted first are the ones with a clear reader problem and a specific example I can use.

## Draft generation

A scheduled automation checks the database for rows marked "ready to draft" and sends them to the OpenAI API with a prompt template I maintain. The template includes:

- Target reader
- Desired word count
- Required section structure
- Tone notes
- A request for one concrete example, one number, and one caveat

Each draft lands in a Google Doc with a title, outline, body, meta description, and suggested tags. The API cost is roughly a few cents per draft, which is cheaper than the time I used to spend staring at a blank page.

## Review

This is where the system earns its keep. I read every draft and do four things:

1. Fix the opening so it sounds like me, not a template.
2. Check every fact, number, and claim against the source.
3. Add one personal detail or field note that the model could not know.
4. Cut anything that sounds padded.

Review takes twelve to twenty minutes per post. When the draft is solid, I change the status to "approved."

## Publishing

Another automation takes approved documents and creates a WordPress draft through the REST API. It sets categories, tags, and a featured image pulled from an image API based on a keyword. It also fills the SEO meta fields.

I still click publish manually. That final check catches layout issues, image mismatches, and awkward formatting. It also prevents a bad draft from going live while I am away from my desk.

## Social and newsletter snippets

Once a post is published, the system generates three short variants for social posts and one snippet for the newsletter. Those go into a scheduling tool. I review them before they are queued because automated social copy often overstates the point.

## Results

The system moved me from about four hours per post to roughly forty-five minutes. I now publish three times per week with the same effort I used to spend on one.

The error rate is low but real: one incorrect statistic slipped through in about forty posts. That is why the review step is non-negotiable.

## The trade-off

The biggest risk is not bad writing. It is polished fluff. If the idea database is thin, the automation produces competent, empty posts very efficiently. Speed amplifies whatever quality exists upstream.

I also still write alt text and fix image mismatches by hand. Automated images are convenient, but they do not always match the example in the text.

## What I would keep manual

If I were rebuilding this from scratch, I would automate capture, drafting, formatting, and scheduling. I would keep three things manual: idea selection, fact checking, and the final publish click. That is the boundary where automation saves time without costing trust.
