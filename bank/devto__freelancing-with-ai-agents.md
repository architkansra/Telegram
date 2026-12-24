# Freelancing with AI agents

# Freelancing with AI Agents: How I Ship Client Work Without Doing Every Step Myself

I freelance as a technical writer and automation consultant. For years, I billed by the hour and did every line of research, drafting, and formatting myself. Then I started building small AI agents to handle the repeatable parts of client projects. I still own the strategy and the final review, but the agents handle the first draft, the data gathering, and the formatting.

An AI agent, in my practice, is a chain of prompts connected to tools—web search, database lookups, file generation—with a loop that lets it correct its own output until it meets a rubric I set. It is not a chatbot I babysit all day.

Here is the workflow I use when I bring an agent into a client engagement.

## Step 1: Pick a repeatable deliverable

I only build agents for work I have already done manually at least three times. Good candidates from my own client list include:

- Competitor research reports
- Newsletter drafts from a set of source links
- API documentation stubs from code repositories
- SEO briefs from a primary keyword and three target URLs

If the task changes every time, an agent is the wrong tool.

## Step 2: Map the manual steps

Before I touch any tool, I write down the exact steps I would take if I were doing the work myself. For a competitor research report, my manual checklist looks like this:

1. Open the client’s spreadsheet of competitor URLs.
2. Visit each homepage and pricing page.
3. Note the top three features, pricing tier, and target audience.
4. Search for recent press mentions of each competitor.
5. Summarize findings into a markdown table.
6. Write a one-paragraph recommendation.

That checklist becomes the agent’s specification.

## Step 3: Choose the stack

I use two stacks depending on the client’s technical comfort.

For low-code orchestration, I use n8n connected to the OpenAI API and Serper for web search. I can hand the n8n workflow to a client and they can see exactly which nodes fire and where the data moves.

For code-heavy tasks—like parsing GitHub repositories or generating structured JSON—I use CrewAI with Python. Each agent in the crew has a role: one researches, one writes, one reviews against my rubric.

I do not switch stacks mid-project. Picking one and staying consistent saves more time than any marginal feature gain.

## Step 4: Build the agent with a rubric

The agent needs a pass/fail standard. For the competitor report, my rubric is:

- Every competitor in the input list has a row.
- Pricing is captured as a monthly number or “contact sales.”
- At least one press mention is included per competitor, or the cell states “none found.”
- Output is valid markdown.

I build the agent, run it on one competitor, and check the output against the rubric. If it fails, I adjust the prompt or add a tool. I repeat until it passes five times in a row.

## Step 5: Keep a human in the loop

I never send agent output directly to a client. The agent produces a first draft. I review it, fix hallucinated URLs, correct pricing that changed since the agent’s training data, and rewrite any section that sounds generic.

This review step takes me about 15 minutes for a report that used to take me two hours to write from scratch.

## Step 6: Price for value, not hours

Because the agent cuts delivery time, hourly billing works against me. I switched to flat-fee pricing for agent-assisted deliverables.

Example: a competitor research report for five competitors.

- Manual time: 4 hours
- Agent-assisted time: 45 minutes (15 minutes setup, 3
