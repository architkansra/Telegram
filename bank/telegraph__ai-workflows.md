# AI workflows

# How I Built an AI Workflow That Runs My Online Writing Business

I used to spend four hours staring at a blank document before typing a single word. That changed when I stopped writing from scratch and started building a pipeline instead.

Here is the exact workflow I run, with the tools and numbers I actually use.

## Step 1: Capture the brief
Clients fill out a short intake form with their topic, target audience, word count, and three reference links. That form feeds directly into an Airtable base I call "Pipeline." Each new record gets a status of "Queued."

I process about twelve briefs per week. Before automation, I copied each one by hand into a spreadsheet and spent twenty minutes just organizing them. Now the form does it in seconds.

## Step 2: Pull source material
I use a no-code automation platform (Make.com) to watch the Airtable base. When a record hits "Queued," the scenario grabs the three reference links and sends them to a research tool that extracts the main text. The cleaned text lands in a Notion database tagged with the client name and project ID.

This step costs roughly $0.12 per project in API fees and replaces what used to be thirty minutes of manual copying and pasting.

## Step 3: Generate the first draft
The automation then sends the research text to a large-language model API with a prompt template I refined over about sixty test runs. The prompt specifies tone, structure, word count, and a rule to never invent statistics. I set temperature to 0.7 and max output to 2,000 tokens.

The model returns a draft in under ninety seconds. I store it back in Notion under a "Draft" status.

## Step 4: Human edit pass
I open the draft, read it once for flow, and spend twenty minutes tightening transitions and verifying any numbers against the source links. I never publish straight from the model. The machine handles structure and first-draft prose; I handle voice and accuracy.

This is the only manual step in the chain, and it brings my total hands-on time per article down from four hours to roughly forty-five minutes.

## Step 5: Delivery and invoicing
Once I mark a Notion record as "Ready," another automation pushes the text to the client’s content management system and triggers an invoice in my billing tool. The client gets an email with the live link and a payment request for the agreed rate, which is typically $150 to $250 per piece depending on length.

## The honest limitation
The system occasionally fabricates a statistic or misattributes a quote, especially when the source material is dense. Because of that, I cannot remove the human edit pass without risking errors. The trade-off is speed versus full autonomy: I save hours, but I still have to read every word before it goes live.

If you are thinking about building something similar, start with one repeatable task—intake, research, or formatting—and automate only that. Add the next piece only after the first one runs without errors for a full month.
