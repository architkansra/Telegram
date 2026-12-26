# Freelancing with AI agents

# How I Use AI Agents to Handle Freelance Client Work

I use AI agents to execute repeatable parts of my freelance projects. An agent, in my setup, is not just a chat window. It is a system that receives a goal, breaks it into steps, uses tools to complete those steps, and checks its own output before I see it.

Here is the workflow I have run for clients across content, data, and light development projects.

## 1. Pick tasks with clear inputs and outputs

I do not use agents for strategy calls, contract negotiation, or anything that requires nuanced judgment. I use them for work where success is easy to verify.

Examples I have automated:

- Building SEO content briefs from a list of competitor URLs
- Cleaning and formatting client spreadsheets before analysis
- Drafting first versions of product documentation from API specs
- Generating outreach lists from public directories

Each task starts with a structured input and ends with a file or text block I can review in under ten minutes.

## 2. Assemble a simple agent stack

My stack has four layers:

- **Model:** A large language model accessed through an API
- **Tools:** A headless browser, a Python interpreter, and a file reader
- **Orchestrator:** A script that loops through steps until the goal is met or a step limit is reached
- **Memory:** A local vector store or a set of markdown files the agent can read and write

I keep the stack small. Complex frameworks add debugging time that erodes the savings from automation.

## 3. Run a repeatable workflow: SEO briefs

This is my most common agent job. A client sends me five competitor URLs and a target keyword.

**Step 1: Crawl.** The agent visits each URL, extracts the main headings, word count, and internal links.

**Step 2: Analyze.** It compares the structures and identifies gaps, such as missing sections or weak calls to action.

**Step 3: Draft.** It writes a brief with a recommended outline, target word count, and a list of keywords to include.

**Step 4: Verify.** It checks that every suggested heading maps to a competitor section or an identified gap.

The whole run takes about eight minutes. Doing it manually took me roughly ninety minutes.

## 4. Keep a human in the loop

I never send agent output directly to a client. My rule is: agent drafts, human signs.

Before delivery I check:

- All facts against the source material
- Links to make sure they resolve
- Tone against the client's style guide
- Brand names and spelling

This review adds five to ten minutes per task, but it prevents the kind of subtle errors that damage client trust.

## 5. Price for value, not for hours

When a task drops from two hours to twenty minutes, hourly billing punishes efficiency. I switched to project-based pricing for agent-assisted work.

If a content brief is worth $200 to the client, I charge $200 whether it takes two hours or twenty minutes. The client pays for the outcome, and I keep the time saved as capacity for higher-value work or additional clients.

## The honest trade-off

Agents are nondeterministic. The same input can produce a different output on a second run, which means I cannot fully delegate without a verification step. The time I save on execution is partially reinvested in reviewing and standardizing the agent's work.
