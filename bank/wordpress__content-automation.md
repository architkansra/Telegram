# Content automation

# Automating Content Production for Niche Sites

I publish twelve articles a week across three niche sites and spend less than five hours on production. The rest happens through an automation pipeline I built and still run weekly. It does not write and publish on full autopilot without oversight, but it removes the blank-page problem and the manual copy-paste work that used to eat my mornings.

Here is the exact stack and workflow I use, with the numbers attached.

## The stack

- **Google Sheets**: Acts as the content buffer and editorial calendar. One row per article, with columns for keyword, target URL, draft status, and publish date.
- **Make.com**: Orchestrates the movement between apps. I could use Zapier, but Make gives me more control over HTTP modules and costs less at my volume.
- **Large language model API**: I send prompts to a model via API, not through a chat interface. This keeps each draft under a few cents in token costs.
- **WordPress REST API**: Pushes the finished draft directly to the site as a pending post.
- **Grammarly and Copyscape**: Manual checks before anything goes live.

## The weekly workflow

**Sunday morning: populate the sheet**
I dump a list of target keywords into the sheet. For each keyword I note the search intent (informational, comparison, or buyer intent) and the monetization method—usually affiliate links or display ads. I aim for twelve rows, one per article.

**Sunday afternoon: generate drafts**
Make watches the sheet. When a row is marked "Ready," it sends a prompt to the API. The prompt includes:
- The keyword
- The intended word count (800 to 1,200 words)
- The outline structure (H2s and H3s)
- A instruction to avoid listicle clichés and keep paragraphs under four lines

The API returns a draft in markdown. Make writes that draft into a second sheet column labeled "AI Draft."

**Monday through Thursday: human editing**
I open each draft and do three things:
1. Replace generic claims with specific numbers or examples from my own testing.
2. Insert affiliate links and internal links to older posts on the same site.
3. Run it through Grammarly and Copyscape.

This editing takes fifteen to twenty minutes per article.

**Friday: publish**
I change the WordPress status from pending to published. Make can handle this automatically, but I keep a manual publish step so I can preview the formatting on mobile before it goes live.

## What the numbers look like

At twelve articles per week, my API spend runs roughly $0.04 to $0.08 per article depending on length. The human editing time is about three hours total. Without the pipeline, producing the same volume would take me fifteen to twenty hours of writing and formatting.

The sites monetize through affiliate commissions and ad revenue. Automation does not create the income by itself; it increases output volume so each site has enough indexed pages to capture long-tail search traffic over time.

## The honest limitation

Automated drafts are structurally sound but thin on lived experience. The model can summarize a product category, but it cannot tell you that a specific tool broke after six months of daily use, or that a settings menu moved after an update. Every monetized page—especially reviews and comparisons—needs a manual fact-check and a personal anecdote before publishing, or the content reads like generic filler and fails to convert.

## Quick-start checklist

If you want to replicate this, start here:

1. Create a Google Sheet with columns for keyword, intent, draft, and status.
2. Connect the sheet to Make.com using the Google Sheets module.
3. Add an HTTP module that calls your chosen language model API with a templated prompt.
4. Map the API response back to the sheet.
5. Add a
