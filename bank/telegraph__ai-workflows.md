# AI workflows

# My AI Workflow for Earning Online Without Burning Out

I used to spend four hours every morning copying client briefs from emails into a spreadsheet, then rewriting product descriptions one by one before pasting them into a website builder. It was repetitive, draining, and capped how much I could earn. I rebuilt that process into an AI workflow that handles the repetition while I focus on editing and strategy.

Here is the exact setup I run.

## Step 1: Intake
Clients fill out a short form with fields for product name, target audience, tone, and key features. The responses land in a Google Sheet. I do not touch the data manually after that.

## Step 2: Automation trigger
I use Make to watch the spreadsheet. When a new row appears, the scenario pulls the brief fields and assembles a prompt for an AI model via API. The prompt follows a fixed structure: role, context, task, constraints, and output format. For example, I tell the model to act as a direct-response copywriter, write in a skeptical but helpful tone, keep paragraphs under three sentences, and return only the body text—no introductions or sign-offs.

## Step 3: Draft generation
The automation sends the prompt and receives a draft back. That draft is pushed into a Notion database with a status set to "Needs Review." I batch these reviews once per day.

## Step 4: Human edit
I spend about ten minutes per piece checking facts, adjusting brand voice, and formatting. I never publish raw AI output. My edit is the quality gate.

## Step 5: Publish and invoice
Once I change the Notion status to "Approved," another automation pushes the text to the CMS and generates a Stripe payment link for the client. The client gets the link automatically, and I get paid without chasing invoices.

## The numbers
Before this workflow, I completed about three projects per week at $50 each. Now I complete nine to twelve projects per week at $150 each. Production time per project dropped from four hours to roughly twenty minutes, including my review. The additional capacity is the difference between scraping by and actually saving money.

## The trade-off
The AI sometimes invents details or misses subtle brand cues. If I skip my review, about one in three pieces contains a factual error or an off-tone phrase. I cannot fully remove the human step without risking client trust, so the workflow saves time but not all labor.

If you are building something similar, start with one repeatable task, connect your tools with an automation platform, and keep a human in the loop for final approval. The technology handles the volume; you handle the standards.
