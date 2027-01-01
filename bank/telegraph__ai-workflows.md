# AI workflows

# The AI Workflow That Runs My Online Earnings

I built an automated content pipeline that handles client requests from intake to delivery without me touching each order. It generates roughly $4,200 per month, and I spend about five hours a week on oversight instead of doing the production work myself.

Here is how the workflow is put together, step by step.

## Step 1: Intake and routing

Clients fill out a short form with their topic, word count, tone, and target audience. The form feeds into Make.com, which watches for new submissions. When a submission arrives, Make creates a record in Airtable with a status of "Pending" and triggers the next scenario. This removes manual copy-pasting and ensures no request gets lost in an inbox.

## Step 2: Research and brief generation

Make sends the form data to the OpenAI API with a prompt that instructs the model to produce a content brief: working title, target keywords, outline with H2 and H3 headings, and a list of source angles to cover. I keep the prompt under 300 words so it runs quickly and cheaply. The brief lands back in the Airtable record, where I glance at it for five seconds before moving on.

## Step 3: Draft production

Once I mark a record as "Approved," a second Make scenario sends the brief to a different OpenAI prompt that writes the full draft. I use a temperature setting of 0.7 so the output stays creative but predictable. The draft saves as a Google Doc in a client-specific folder, and the client receives an email with a view-only link.

## Step 4: Delivery and payment

The same scenario that creates the Google Doc also generates a Stripe invoice for the agreed rate—usually $95 to $125 per piece—and emails it to the client. When payment clears, Airtable updates the status to "Paid" and the workflow is complete.

## The numbers behind it

- Monthly tool stack cost: $89 (Make, Airtable, OpenAI API usage, Stripe fees)
- Initial setup time: roughly 14 hours across two weekends
- Average output: 40 pieces per month
- My active involvement: one quick review per brief and a final read of each draft before delivery

## The honest limitation

I cannot fully walk away from this system. The AI occasionally invents statistics, misattributes quotes, or drifts off the requested tone. If I skip my review step, clients notice. The trade-off is that I traded upfront setup time and permanent light oversight for a workflow that produces income while I am not actively writing.

If you are building something similar, start with one repeatable service, automate the intake first, and only add AI generation once the manual process is boring and predictable.
