# AI workflows

# My AI Workflow for Automated Online Income

I run three niche sites using a single AI workflow that handles research, drafting, and publishing without me touching every piece. The system has been running for over two years, and it produces roughly 20 articles per month across those sites. Here is exactly how it is built, what tools I use, and where it still fails.

## The stack

I use five tools, connected by an automation platform:

- **Airtable**: A topic queue with columns for keyword, target word count, status, and publish date.
- **Make.com**: The glue that watches the Airtable base and passes data between steps.
- **Perplexity API**: Pulls current source material and citations for the topic.
- **OpenAI API**: Generates outlines and first drafts using a saved prompt template.
- **WordPress**: Receives the finished draft via webhook and sets it to draft status.

I pay for API usage directly. I do not use a middleman wrapper app that charges a monthly seat fee per writer.

## The workflow, step by step

**Step 1: Queue the topic.**  
I add a row to Airtable with a keyword and a target length, usually between 1,200 and 1,800 words. I set the status to "Pending." I queue about 20 topics at the start of each month.

**Step 2: Research.**  
When Make.com sees a new "Pending" row, it sends the keyword to the Perplexity API and asks for five relevant sources with URLs. It saves those links back into the Airtable record.

**Step 3: Draft.**  
Make.com sends the keyword, word count, and source links to the OpenAI API with this instruction: write an outline first, then a first draft that cites the sources inline. The model returns the draft in roughly 90 seconds. Make.com writes the result into a "Draft" field in Airtable.

**Step 4: Human edit.**  
I open the record, read the draft, fix the voice, and verify the citations. I change the status to "Ready." This takes me about 15 to 20 minutes per article. I never publish directly from the model output.

**Step 5: Publish.**  
When the status flips to "Ready," Make.com pushes the title, body, and meta description to WordPress as a draft post. I log in once a week, give each post a final glance, and hit publish.

## The numbers

- **Setup time:** One weekend to map the Airtable base and write the Make.com scenarios.
- **Monthly output:** 20 articles across three sites.
- **Time spent per article:** About 20 minutes of human editing.
- **Time saved:** Roughly 3 hours per article compared to writing from scratch.
- **Error rate:** Before I added a citation-verification step, about four out of ten drafts contained a broken link or a misattributed fact. After adding that step, it dropped to about one in ten.

## The honest limitation

The trade-off is that the system still requires a human editor who knows the niche. The AI can produce a structurally sound article, but it cannot tell when a source is outdated, when a tone is off-brand, or when a claim needs more nuance. If I skip the edit step, the site’s credibility drops fast, and the automation becomes a liability instead of an asset.

## Why this lasts

I built this workflow around APIs and spreadsheets, not around a single trending app or social platform. If one tool changes its pricing, I swap in another. The logic stays the same: queue, research, draft, edit, publish. That is the part worth automating.
