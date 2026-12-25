# AI workflows

# How I Built an AI Workflow That Writes and Publishes Client Content

I spent three years writing every client newsletter by hand before I stopped. The turning point came when I realized I was spending six hours on research and formatting for every 800-word piece, and still charging the same flat rate. I built an automated workflow to handle the repeatable parts, and now I finish the same volume of work in about a quarter of the time.

Here is the exact setup I use.

## The tools in the stack

- **Google Sheets** — the input database where I log client topics, source URLs, and target word counts
- **Make.com** — the automation platform that moves data between apps without code
- **Perplexity API** — pulls source material and summarizes background research
- **Anthropic Claude** — writes the draft based on the research summary and client style guide
- **Airtable** — holds the draft, client feedback, and final approval status
- **WordPress** — receives the published post via webhook

## The workflow, step by step

**Step 1: Log the job.** I add a row to a Google Sheet with the client name, topic, three source URLs, target word count, and tone notes. A Make.com scenario watches that sheet and triggers when a new row appears.

**Step 2: Research.** The scenario sends the source URLs to the Perplexity API with a prompt to extract key facts, quotes, and statistics. It returns a structured summary under 400 words.

**Step 3: Draft.** That summary, plus the client’s tone notes from the sheet, goes to Claude via API. I use a saved system prompt that instructs the model to avoid passive voice, keep paragraphs under four sentences, and include a specific call-to-action at the end. Claude returns a markdown draft.

**Step 4: Review.** The draft lands in an Airtable base. I open it, check for hallucinated statistics, adjust any brand-specific phrasing, and move the status to “Approved.” This manual check takes me roughly 12 minutes per article.

**Step 5: Publish.** Once approved, Make.com pushes the markdown to WordPress as a draft post, sets the category, and schedules it. I get an email notification when it is live.

## What it actually saves me

Before automation, one 800-word article took me about six hours from research to publication. Now the full cycle, including my human review, takes 22 minutes. I produce roughly 14 pieces per week across four clients. API costs average about $4 per article, while I bill clients $120 per piece. The margin difference is what makes the system worth maintaining.

## The honest limitation

The workflow breaks down if I skip the human review step. AI still invents statistics, misattributes quotes, and occasionally misses a client’s banned terminology. When I have pushed drafts straight to publication without reading them first, about one in four articles needed a correction after going live. The automation handles the labor, but it does not replace editorial judgment.
