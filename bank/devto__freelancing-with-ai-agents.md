# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-Offs

I used to bill 40 hours for a competitor research report. Now I bill 8. The difference is not that I work faster; it is that I delegate the repetitive legs of the project to AI agents and spend my hours on judgment, editing, and client communication.

An AI agent, in my setup, is not just a chat window. It is a system that can take a goal, break it into subtasks, and use tools—such as a web browser, a code interpreter, or a document parser—to complete them with minimal hand-holding. I run three types in my freelance practice: a browser agent that navigates sites and extracts data, a coding agent that writes and executes scripts to clean that data, and a research agent that reads long PDFs and summarizes findings.

Here is the workflow I use for a typical client project.

## Step 1: Define the output manually

Before any agent touches a project, I write a one-page brief with the client. It specifies the exact deliverable, the sources they trust, and the format they expect. Agents are good at execution, but they are bad at figuring out what a client actually wants. I never skip this step.

## Step 2: Give the agent a plan, not a wish

Instead of saying "research my competitors," I give the agent a structured plan:

1. Visit the websites of the five competitors listed in the brief.
2. Extract their pricing tiers, feature lists, and customer testimonials.
3. Save each page as a markdown file in a shared folder.
4. Flag any pricing page that requires a login or a demo request.

I set a budget for the agent run—usually a maximum number of steps or a dollar cap on API calls—so a misconfigured loop does not burn through my margin.

## Step 3: Run with checkpoints

I let the agent work, but I review its output at two points: after the data collection phase and after the synthesis phase. If the browser agent missed a page or pulled the wrong pricing table, I catch it before the coding agent builds a spreadsheet on bad data.

For coding agents, I require that every script prints its assumptions. If a script says "assumed all prices are in USD" but the client operates in euros, I fix the prompt and rerun rather than editing the output by hand.

## Step 4: Human QA and delivery

I read every line of the final deliverable. Agents hallucinate. They will confidently invent a competitor's enterprise tier or misread a footnote. My job is the editor, not the typist. Once I approve the draft, I deliver it in the client's preferred format—usually a Google Doc, a Notion page, or a PDF.

## The numbers

On a standard market-analysis project, my old process took about 12 hours: four hours of searching, four hours of copying and pasting, and four hours of writing. With agents, the same project takes three hours of agent supervision and two hours of editing. I charge a flat project fee, so my effective hourly rate has roughly doubled.

I keep agent-related costs under 15 percent of project revenue. That includes API fees and compute time. If a project is small enough that agent costs would eat 30 percent of the fee, I do the work manually.

## The honest limitation

Agents fail silently and at scale. A tired human might miss one competitor; an agent can miss all five and present a polished report that looks complete. Because agents work fast, they generate a lot of plausible-sounding wrong information quickly. I spend more time verifying agent output than I used to spend doing the initial research myself. The trade-off is speed for vigilance.

If you are considering this model, start with one repeatable task—such as pulling
