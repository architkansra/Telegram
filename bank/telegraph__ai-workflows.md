# AI workflows

# Building a Repeatable AI Workflow That Runs Without Me

I started using AI to handle client intake and content drafting because I was spending too much time copying details from emails into spreadsheets, then rewriting the same information into project briefs. I built a workflow that moves information from one tool to another with almost no manual typing.

Here is the system I use, the tools I pay for, and the one trade-off I accept.

## The tools in my stack

I run the workflow with four main pieces:

- **Make** (or Zapier): the automation layer that watches for new input and pushes data between apps.
- **OpenAI API**: the model that drafts text based on my templates.
- **Airtable**: the database where client details, project status, and drafts live.
- **Notion**: where I review AI output before it goes to a client.

The combined monthly cost stays under one hundred dollars, which I offset with just one saved hour of billable work.

## How the workflow works, step by step

**Step 1: Trigger.**  
A potential client fills out an intake form on my website. Make watches that form and captures the submission the moment it arrives.

**Step 2: Parse.**  
Make pulls out the name, email, project type, budget range, and deadline. It writes those values into a new row in Airtable.

**Step 3: Draft.**  
Make sends the parsed details to the OpenAI API with a prompt I wrote once and saved. The prompt tells the model to write a one-page project brief in a friendly but professional tone, using the client’s budget and timeline as constraints. The model returns a draft.

**Step 4: Review.**  
The draft lands in a Notion page linked to that client’s Airtable record. I read it, change a sentence or two if needed, and check a box marked “Approved.”

**Step 5: Deliver.**  
Once I check the box, Make sends the brief to the client by email and adds an invoice line item to my accounting sheet. The whole sequence takes about ninety seconds from form submission to delivery.

## The prompt I use

I keep the prompt short so the output stays consistent:

> Write a one-page project brief in a friendly but professional tone. Include a summary of the client’s needs, a suggested scope, a timeline based on the stated deadline, and a budget note based on the stated range. Do not invent features the client did not request.

I paste this into the OpenAI module in Make and map the form fields into the variables. Because the prompt never changes, the briefs sound like they came from the same person every time.

## Numbers that matter

- Time spent on intake per client: about two minutes, down from twenty-five minutes.
- Drafts generated per month: roughly forty, depending on lead volume.
- Manual edits required: usually one or two sentences per brief.
- Operations used in Make: under one thousand per month, which fits on the free tier for my volume.

## The honest limitation

The biggest trade-off is that AI sometimes misses nuance. If a client writes “I need something like what my competitor has” without naming the competitor, the model will guess, and I have to catch that guess before the brief goes out. I never let a draft reach a client without reading it first. Automation handles the logistics; I still handle the judgment.

## Why this is worth maintaining

Once the workflow is built, it runs whether I am at my desk or not. New submissions get logged, drafted, and queued for review while I sleep. The system does not replace my expertise; it removes the copying and pasting that used to eat my morning.
