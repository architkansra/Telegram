# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-Offs

I started using AI agents for client work after I spent a full Saturday manually copying contact information from 40 websites into a spreadsheet. That was the last time I did that by hand.

When I say "AI agent," I do not mean a chat window where I paste prompts and read replies. I mean a system that receives a goal, breaks it into steps, uses tools to act on those steps, and returns a finished artifact. The difference is that I am editing output instead of generating every line from scratch.

## The stack I actually use

My setup is deliberately boring. I use a large language model API as the reasoning layer, a headless browser controller for navigating websites and extracting data, and a lightweight task runner that chains steps together. I run the logic on a small virtual private server and trigger jobs from a terminal or a simple internal form. I store results in a spreadsheet or a client-facing database, depending on what the project requires.

I do not pay for a dedicated "agent platform" subscription. I glue the pieces together with a few hundred lines of Python and shell scripts. The total monthly infrastructure cost is under $30, plus API usage that usually lands between $15 and $60 depending on how much browsing and text generation a job requires.

## A concrete project example

A client needed a shortlist of potential partnership targets. They gave me three criteria: companies in a specific niche, websites with a public contact email, and a minimum traffic threshold I could verify through public tools.

I gave the agent a list of 120 seed URLs and the validation rules. The agent visited each page, checked for a contact email, scraped the traffic estimate from a public widget, and wrote a row to a CSV only when all three conditions passed. It flagged 27 sites for manual review because the email was hidden behind a form or the traffic number was ambiguous.

The agent ran for about 45 minutes. I spent 20 minutes reviewing the flagged rows and sent the client 43 qualified leads. I billed the project at a flat rate that reflected the delivered list, not the hours I sat at the keyboard. My effective hourly rate for that engagement was roughly four times what I would have earned doing the same research manually.

## How I handle clients and disclosure

I tell clients upfront that I use automated tools as part of my delivery process. I do not hide it, and I do not present agent output as purely manual craftsmanship. Most clients care about the result, not the method, but they do care about accuracy.

My standard agreement includes one line stating that final deliverables are reviewed by me before submission. That protects both of us. If an agent misreads a page or hallucinates a phone number, I catch it before the client sees it.

I also avoid agents for work that involves private credentials unless the client has explicitly approved the security model. I will not feed a client's API keys or password-protected dashboards into an agent I do not fully control.

## Pricing changed, but not in the way I expected

I initially thought agents would let me lower my prices and win more volume. Instead, I raised my rates for projects where agents handle the repetitive layer. I price based on the value of the curated output, not the time saved. Clients pay for the list, the report, or the cleaned dataset. They do not pay me to watch a browser click through pages.

The side effect is that I take on more projects because the intake work is faster. My annual project count went up, but my weekly hours stayed flat.

## The honest limitation

Agents are brittle when the target changes. A website redesign, a new CAPTCHA, or a renamed navigation menu can break a workflow that worked last month. I have lost entire mornings rewriting
