# AI workflows

# How I Built an AI Workflow That Runs My Side Income

I do not write every product description, email sequence, or social caption by hand anymore. I built a pipeline that takes raw inputs from a spreadsheet, runs them through a language model, checks the output against a rule set, and pushes finished copy to a publishing queue. The whole thing runs without me touching it most days, and it earns a steady monthly sum from clients who pay per piece.

Here is how the workflow is put together, what it costs, and where it still falls short.

## The tools I use

I run the automation on n8n, self-hosted on a small virtual private server that costs about five dollars a month. The core logic lives in a Google Sheet: column A holds the product name, column B holds the raw features, and column C is where the finished copy appears.

The language model connects through an API. I pay per token, and for the volume I run—roughly eight hundred short pieces a month—the API bill comes to under thirty dollars. I also use Airtable as a staging area for client approvals, and Zapier to move approved copy into the client’s content manager.

The stack costs me less than fifty dollars a month in total, not including my time.

## The workflow step by step

**Step 1: Intake.**  
I paste a client brief into the first tab of the Google Sheet. Each row is one job. A status column marks the row as “pending.”

**Step 2: Trigger.**  
n8n watches the sheet. When it sees a row marked “pending,” it grabs the product name and features and sends them to the language model with a prompt I wrote once and have not changed in months. The prompt specifies tone, word count, and a forbidden-words list.

**Step 3: Generation.**  
The model returns draft copy. n8n writes that draft into column C of the sheet and flips the status to “review.”

**Step 4: Human check.**  
I open the sheet once a day and scan the “review” tab. I change about one in ten drafts—usually fixing a wrong product detail or tightening a sentence. Then I flip the status to “approved.”

**Step 5: Delivery.**  
Zapier sees “approved,” pulls the finished copy, and posts it to the client’s folder or publishing platform. The client gets an email notification, and I mark the row as “done.”

From intake to delivery takes about fifteen minutes of my attention per batch, and most of that is the daily scan.

## The numbers

Last month I processed 820 pieces through this pipeline. My direct time investment was roughly six hours. The effective rate works out to well above minimum wage once the API and server costs are subtracted. The system does not scale infinitely—at very high volume the API costs rise linearly—but for a solo operation it handles the load comfortably.

## The honest limitation

The trade-off is voice. The model produces clean, grammatical copy, but it smooths out the idiosyncrasies that make a brand sound like a person rather than a document. I still have to rewrite anything that needs a strong opinion, a distinct personality, or humor. If you need copy that sounds like a specific founder speaking, this workflow will get you 80 percent of the way there, but the last 20 percent requires a human ear.
