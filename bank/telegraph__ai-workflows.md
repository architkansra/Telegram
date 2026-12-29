# AI workflows

# The AI Workflow That Runs My Content Business

I start every Monday by checking a spreadsheet, not a blank document. The sheet has three columns: a keyword, a target word count, and a status. When I mark a row as "ready," a chain of tools takes over and returns a finished draft to my inbox about four minutes later. I have been running this setup for several years, and it produces roughly twenty pieces of content a month for sites I own or manage.

Here is the exact workflow, tool by tool.

## Step 1: The trigger lives in Google Sheets

I keep a master list of topics in Google Sheets. Column A is the keyword. Column B is the target length. Column C is a dropdown with three options: "idea," "queued," and "published." I use Make to watch that sheet. The moment I change a cell to "queued," the automation starts.

I chose Make because it lets me string together modules visually, and it handles errors better than a simple one-step zap. If the OpenAI API times out, Make retries the module three times before flagging the row in red.

## Step 2: Research happens through an API

Before any writing begins, the workflow pulls context. I send the keyword to Perplexity's API with a prompt that asks for five recent, verifiable facts and two opposing viewpoints on the topic. The response gets saved back to the sheet in a notes column.

This step costs roughly two cents per query. It prevents the writer from inventing statistics, which was my biggest problem when I used a language model alone.

## Step 3: The first draft is written by Claude

The research notes and keyword go into Claude via API. My prompt specifies:

- Word count from column B.
- A headline under sixty characters.
- Three subheadings.
- No fluff introductions.
- A citation format for any fact pulled from the research step.

The output lands in an Airtable base as a new record. I set the temperature to 0.7 so the tone stays consistent but not robotic.

## Step 4: A second model edits for structure

Before I see anything, the draft passes through a second model—currently GPT-4 via API—with a strict editing prompt. It checks for:

- Passive voice.
- Sentences longer than twenty-five words.
- Repeated phrases.
- Missing subheadings.

It returns a cleaned version and a confidence score from one to ten. Anything below seven gets routed to a "needs review" view in Airtable. I never publish anything below a seven without reading it myself.

## Step 5: Publication goes to WordPress as a draft

When I open Airtable and click "approve," Make pushes the headline, body, and meta description to WordPress as a draft post. It does not publish automatically. I get an email notification with a link to the dashboard.

I still write the final paragraph by hand. It takes ninety seconds, and it is the only part of the piece that sounds like me rather than like a workflow.

## The numbers behind the system

Running twenty articles a month costs me about forty dollars in API fees and platform subscriptions. My time investment is roughly forty minutes total: ten minutes to fill the sheet, twenty minutes to review and approve drafts, and ten minutes to add the closing paragraphs and hit publish.

Before I built this, the same volume took me about ten hours of writing and editing. The trade-off is not zero effort; it is shifted effort. I spend more time curating and less time typing.

## The honest limitation

The workflow breaks when a source website changes its structure. Perplexity may return a dead link, or the research module may pull a fact from a page that no longer exists. I have published one piece with a wrong citation because I trusted the automation too far. Now I spot-check
