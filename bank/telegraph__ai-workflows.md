# AI workflows

# How I Automated My Research With an AI Workflow

I used to spend four hours every Monday copying research notes into a spreadsheet, then drafting summaries by hand. Now I do it in twenty minutes. The difference is a three-step AI workflow I built myself.

Here is how it works.

**Step 1: Capture.** I drop raw notes into a Notion database. Each entry has a title, a source URL, and a text block for the material I want processed.

**Step 2: Trigger and process.** I use Make.com to watch that database. When a new entry appears, the scenario sends the text block to the Anthropic Claude API with a prompt I wrote once and saved as a template. The prompt asks for a 150-word summary, three key takeaways, and a confidence score from one to ten.

**Step 3: Distribution.** Make.com writes the summary back into the same Notion page and sends me a Slack notification with a link. I open it, read the confidence score, and decide whether to publish or rewrite.

The stack costs me about $18 a month in API credits plus the Make.com subscription. Before I set this up, I was paying myself roughly $60 a week in lost time to do the same work manually.

There is one trade-off I cannot ignore: the model occasionally invents a source or misreads a detail, so I still proofread every output before it goes live. The workflow saves hours, but it does not remove the need for a human editor.
