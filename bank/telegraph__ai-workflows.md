# AI workflows

# Building an AI Workflow That Runs Without Me

I started automating content research because I was spending four hours every Monday copying competitor headlines into a spreadsheet. That was before I connected an API to a database and let a language model draft the first pass. The system still runs while I sleep, and I only touch it to approve or reject what it produces.

## The stack I use

I run this on four tools:

- **Airtable** for the queue and draft storage
- **Make** for the automation scenario
- **OpenAI API** for text generation
- **Slack** for notifications

Monthly cost: Airtable stays on the free tier, Make is about $9, and my API usage averages $12 to $18 depending on volume. I do not pay for a separate AI writing platform.

## The workflow, step by step

**Step 1: Queue the topic.**  
I paste a keyword or competitor URL into an Airtable base called "Topic Queue." Each row gets a status field set to "Pending."

**Step 2: Trigger the scenario.**  
Make watches the base. When a row flips to "Pending," the scenario pulls the URL or searches the keyword, grabs the visible text from the page, and passes it to the next module.

**Step 3: Generate the brief.**  
I send the page text to the OpenAI API with a prompt that asks for three things: the main argument, the weakest point in the competitor's coverage, and a suggested angle for my own piece. The model returns roughly 150 words.

**Step 4: Save the draft.**  
Make writes that output into a second Airtable table called "Drafts," timestamped and linked back to the original topic row.

**Step 5: Alert me.**  
A Slack message hits my channel: "Draft ready for review." I open Airtable, read the model's output, and either edit it into a publishable piece or delete it and move on.

## What the numbers look like

I queue about 20 topics per cycle. The full automation run takes roughly eight minutes from trigger to Slack notification. Writing a first draft from scratch used to take me 35 to 45 minutes per topic. With the workflow, I spend about 12 minutes editing the model's output. That puts my effective production rate at roughly five pieces per hour instead of one.

One concrete example: I fed the model a competitor article on running shoes for flat feet. It extracted four recurring complaints—arch support, sizing inconsistency, heel slip, and sole durability—and suggested an angle built around what podiatrists check before recommending stability shoes. I turned that into a full article in under fifteen minutes.

## The honest limitation

The model sometimes invents statistics or attributes quotes to sources that do not exist. I never publish without checking every number and name it mentions. The time I save in drafting gets spent verifying facts, so the workflow is a force multiplier for research, not a replacement for editorial judgment.

## Why it matters

This setup is not a money printer. It is a filter that removes the blank page. I still decide what gets published, but I no longer start from zero. The machine handles the gathering and the first draft; I handle the judgment and the final polish.
