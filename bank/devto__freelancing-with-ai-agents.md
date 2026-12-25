# Freelancing with AI agents

# Freelancing with AI Agents: My Client Workflow

I closed a $2,400 content automation project for a logistics client last year. The delivery took me eight hours of active work across two weeks. The rest was handled by software I programmed to plan, draft, and review its own output before I ever looked at it.

That is what freelancing with AI agents looks like for me. It is not a magic button. It is a layer of autonomous software that sits between a client brief and my final invoice.

## What I mean by an agent

An agent is software that receives a goal, breaks it into steps, chooses which tools to use, and executes those steps with minimal hand-holding. Unlike a simple chatbot that answers one question and stops, an agent can browse a website, read the results, decide the information is insufficient, run a new search, and write a summary document—all without me typing another prompt.

I run my agents on a stack that includes a local LLM runner, a browser automation library, a vector store, and an orchestration framework. I do not share version numbers because they change, but the categories matter: language model, browser control, memory storage, and task chaining.

## My standard client workflow

### Step 1: Scope extraction

When a client sends a brief, I paste it into an agent configured to extract deliverables, deadlines, assumptions, and risks. The agent outputs a markdown scope document. I read every line and edit the parts where the agent guessed wrong. This step saves me about thirty minutes per project and prevents scope creep later.

### Step 2: Research and competitor analysis

For research-heavy work, I give the agent a list of competitor URLs and a set of questions: pricing models, feature gaps, target audience language. The agent visits the pages, pulls relevant sections, and saves them to a shared client folder. I spot-check three random links per batch to verify the agent did not hallucinate a price or misread a feature list.

### Step 3: Drafting and self-editing

For writing deliverables, I use a multi-agent loop. One agent drafts an outline based on the approved scope. A second agent writes the section content. A third agent reviews the draft against the client’s style guide and flags tone issues or unsupported claims. I review the final draft myself before delivery. A typical 1,000-word article takes about twenty minutes to generate and forty-five minutes for me to edit and format.

### Step 4: Delivery and revision handling

I push final files to the client’s preferred folder. If they request revisions, I feed the feedback back into the agent with instructions on what to change. The agent produces a revision draft, and I apply my judgment before sending it over.

## Numbers I track

I bill $120 per hour for strategy and review work, and I quote fixed prices for deliverables built with agent assistance. On a standard four-article package, my effective hourly rate lands around $180 because the production time drops while my advisory time stays constant. I keep agent usage under 30 percent of the total billable hours on any project so that if a tool breaks or a model behaves unpredictably, I can still finish the work manually without missing a deadline.

## The honest limitation

Agents hallucinate. They will invent statistics, misattribute quotes, and confidently summarize a page they never actually loaded. I treat every agent output as a first draft written by a fast but careless junior freelancer. The trade-off is speed versus trust: I move faster, but I cannot outsource final accountability. If something goes wrong with a client deliverable, the responsibility is mine, not the software’s.

## What I would tell someone starting out

Pick one repeatable task in your freelance work—proposal drafting, research summarization, or code scaff
