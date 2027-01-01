# Freelancing with AI agents

# How I Freelance Using AI Agents

The first client paid me $400 to clean and categorize 2,000 product listings. I did not open a spreadsheet and edit rows by hand. I wrote a short script that read each row, asked a language model to decide the correct category, and wrote the result back. That was my first freelance job delivered by an agent.

Since then, I have built a small practice around this model. I do not sell hours. I sell completed work, and I use agents to do the repetitive parts.

## What I mean by an agent

An agent, in my workflow, is a program that loops through a task without me clicking buttons for every item. It takes an input, uses a language model to decide what to do next, executes an action—fetching a page, calling an API, writing a file—and then repeats or stops based on the result. The human part is setting the rules, checking the first few outputs, and handling exceptions.

## The stack I use

I keep the stack boring so it does not break under me.

- Python or Node.js for the glue code
- A headless browser controlled through a standard automation library when I need to interact with websites
- An LLM API for classification, extraction, and drafting
- A simple database or even Google Sheets for input and output
- Git for version control

I do not chase new agent frameworks every month. Stability matters more than novelty when a client is waiting on a deliverable.

## How I find work suited to agents

Not every freelance project fits. I look for work that meets three conditions:

1. The input is structured or semi-structured (CSV, JSON, URLs, text files).
2. The rule set can be written down ("if price is missing, mark as incomplete"; "if the email contains 'unsubscribe', skip it").
3. The volume is high enough that manual work is painful but low enough that a script can finish it in minutes.

Typical projects include lead enrichment, product categorization, SEO metadata generation, and turning long-form articles into social media posts.

## My delivery workflow

Step one: I scope the project as a deliverable, not an hourly engagement. If a client wants 500 company profiles researched, I quote a flat price for 500 profiles.

Step two: I build a pilot. I run the agent on 10 to 20 items and manually verify every result. If the language model misclassifies two out of twenty, I tighten the prompt before running the full batch.

Step three: I run the full job. I log errors to a separate file so I can review failures instead of letting silent bad data reach the client.

Step four: I deliver the output in the format the client requested—usually CSV, JSON, or a direct import into their CRM—and I include a short note about any rows that needed manual review.

Step five: I invoice for the completed batch. My rates have ranged from $0.50 to $3.00 per item depending on complexity, which usually works out to a much higher effective hourly rate than if I did the work manually.

## One honest limitation

Agents are brittle when the underlying source changes. If a website updates its layout or an API changes its response format, the agent can break mid-job. I have had to refund or redo work because a scraper started returning empty fields after a site redesign. I now build in validation checks and budget time for maintenance, but I cannot fully automate away the need to monitor what the agent is doing.

## What I would do differently if I started over

I would spend less time trying to make the agent fully autonomous and more time making the human review step fast. A good interface for approving or rejecting batches saves more time than a marginally smarter prompt.

Freelancing with agents is
