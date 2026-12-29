# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without Burning Out

I used to quote retail website builds at three weeks. I now quote them at four days. The difference is not a faster keyboard. It is a team of AI agents that handle the repetitive layers of the work while I handle the decisions.

Here is how I actually do it, what I charge, and where the system breaks down.

## What I mean by "agents"

I do not mean a chatbot that writes emails. I mean autonomous loops that take a goal, break it into subtasks, execute them, review the output, and correct course without me clicking "continue" at every step.

For client work, I run three agents:

1. **Research agent** – scrapes a client’s existing site and competitor pages, then outputs a structured content brief.
2. **Build agent** – scaffolds the project structure, writes boilerplate components, and runs linting fixes.
3. **QA agent** – crawls the staging site, flags broken images, missing alt text, and contrast issues, then generates a task list.

I orchestrate them with a combination of Cursor for code generation, Make for workflow automation, and a lightweight agent framework I self-host. I do not use every tool at once. I pick two per project depending on whether the deliverable is code, content, or data.

## A concrete project walkthrough

A client needed a product catalog migrated from an old platform to Shopify, with SEO descriptions written for 120 products.

Without agents, this is a two-week job: copy-paste products, write descriptions, format meta tags, upload images, check links.

With agents, here is the actual sequence:

- **Step 1:** I export the old product CSV. The research agent reads it, identifies missing fields, and flags 14 products with broken SKUs. I fix those manually in 20 minutes.
- **Step 2:** The build agent maps the old fields to Shopify’s schema and generates a new CSV. It also writes draft SEO descriptions using a tone prompt I saved from a previous client. Output: 120 rows in about eight minutes.
- **Step 3:** I review the descriptions in a spreadsheet. I rewrite about 18 of them because they sound generic. That takes 90 minutes.
- **Step 4:** The build agent pushes the CSV to Shopify via API and uploads the image folder.
- **Step 5:** The QA agent crawls the staging store. It finds three missing images and two duplicate meta descriptions. I fix them in 30 minutes.

Total billable time: six hours spread across two days. Client price: $2,400. My effective rate: $400/hour. If I had done this manually, I would have charged $1,800 for two weeks of work and burned out on copy-pasting.

## How I price and disclose

I do not charge by the hour for agent-assisted work anymore. I charge per project outcome. If a website build is worth $4,000 to the client, it does not matter whether I deliver it in four days or four weeks. The value is the same.

I disclose agent use in my contract under a single line: "Portions of deliverables may be generated or accelerated using AI tooling under human supervision." Clients have never pushed back. What they care about is the deadline and the quality.

One rule I follow: I never send raw agent output to a client. Every line of code and every paragraph of copy gets read by me first. If I cannot explain why a piece of code exists, it does not ship.

## The honest limitation

Agents are bad at context they were not explicitly given. The research agent will miss a client’s unwritten brand voice unless I paste in three examples of past
