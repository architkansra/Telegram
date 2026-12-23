# Content automation

# How I Built a Content Automation Pipeline That Actually Publishes

I run a small niche site that needs steady output, and for a long time the bottleneck was not ideas or writing speed. It was the mechanical work between a finished draft and a live post: formatting, tagging, scheduling, internal linking, and cross-posting. I automated that middle layer, and the result was roughly 4 hours of weekly manual work dropping to about 35 minutes, mostly for review. This is the exact setup, with the parts that broke and the one trade-off I still live with.

## The shape of the pipeline

The system has five stages, in order:

1. Source ideas from a backlog of keywords and notes.
2. Draft with a language model using a fixed prompt template.
3. Run an automated quality gate.
4. Publish to WordPress via the REST API.
5. Distribute snippets to two channels.

Nothing here is exotic. The value is in the order and in the gates between stages, not in any single tool.

## Tools and the actual numbers

- **n8n** (self-hosted) as the orchestrator. One workflow, 14 nodes.
- **OpenAI API** for drafting. I budget 0.003 dollars per 1,000 tokens and cap each post at 1,800 words of output.
- **WordPress REST API** with application passwords. No plugin required for publishing.
- **Ahrefs-ish keyword list** kept in a Google Sheet with columns: keyword, intent, target URL, status.
- **Buffer** for social snippets, fed by the same workflow.

Total monthly cost for the automation layer itself: about 12 dollars in API spend plus the server I already had. The site earns enough from ads to cover that several times over, which matters because it keeps the project honest.

## Step-by-step setup

### 1. The backlog sheet

I keep a Google Sheet with 120 rows at any time. Columns: keyword, search intent, internal link target, status (idea, drafted, reviewed, live). A new row gets added whenever I find a gap. Nothing gets drafted without a row, because the row is what gives the draft its context and its internal link.

### 2. The drafting node

n8n pulls the oldest row with status "idea", then calls the OpenAI API with a prompt template I keep in a separate file. The template includes:

- Target keyword and intent.
- Required H2 sections (I list 4 to 6).
- A tone note: first-person, concrete numbers, one limitation.
- A forbidden list: no dates, no "in this article", no filler transitions.

I ask for 1,200 to 1,800 words. Longer posts consistently underperformed for me, so I capped it. The draft lands in a WordPress draft post via the REST API with status set to "draft", never "publish".

### 3. The quality gate (this is the part most people skip)

Before anything goes live, four checks run automatically:

- Word count between 900 and 1,900.
- At least 3 internal links present, pointing at real URLs from the sheet.
- No banned phrases (a regex list of about 40 strings).
- Readability score above 60 on the Flesch-Kincaid test, computed with a small Python node.

If any check fails, the workflow stops and emails me the draft with the failure reason. Roughly 1 in 4 drafts fails at least one check, usually the internal link count. That failure rate is a feature, not a bug. It is the filter that keeps the published output usable.

### 4. Publishing

Once a draft passes the gate, I still do a manual review of about 8 minutes. I check facts, remove anything that sounds off, and add a personal anecdote if the draft is too sterile. Then I flip status to "publish" through the WordPress REST API from a button in n8n. Scheduling is handled by setting `date` to a future timestamp; I publish 3 times a week, spaced out.

### 5. Distribution

The same workflow takes the published post's title, URL, and a 2-sentence summary, and pushes a snippet to Buffer for two channels. No more. I tried five channels once and the engagement per channel dropped to noise.

## The honest trade-off

Automation here trades **voice for volume**. The drafted posts are competent and structured, but they read flatter than something I wrote from scratch. My manual review adds back some personality, but not all of it. The honest limitation: posts that originate from this pipeline get about 60 percent of the organic traffic of posts I wrote entirely by hand, measured over a comparable period. I accept that because the pipeline lets me cover topics I would otherwise never get to, and a 60-percent post that exists beats a 100-percent post that does not.

If your niche rewards deep expertise and personal experience, automate the scaffolding, not the thinking. Keep the parts where your judgment matters in human hands, and automate the parts that are genuinely mechanical. That line is the whole game.
