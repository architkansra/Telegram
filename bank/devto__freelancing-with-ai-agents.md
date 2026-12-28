# Freelancing with AI agents

# Freelancing With AI Agents: My Client Workflow

I use AI agents to handle the repetitive parts of freelance projects so I can focus on the work clients actually pay me for. My setup is not a fully autonomous business. It is a collection of deterministic scripts and LLM calls that I trigger manually, review at every step, and sign off on before delivery.

Here is the exact workflow I run, the tools I use, and the numbers behind it.

## The stack

- **n8n** for workflow orchestration. I self-host it on a small VPS.
- **OpenAI API** for the language models. I use a cheaper model for research and summarization, and a more capable model for drafting and editing.
- **Serper API** for web search results that feed into the research agent.
- **Google Docs API** to write the final draft directly into a client-facing document.
- **Slack** for notifications when an agent finishes a step or hits an error.
- **Trello** as the intake board. A new card creates the trigger.

Total monthly tool cost: roughly $60 to $90, depending on API usage volume.

## How a project moves through the system

### Step 1: Intake
The client fills out a Typeform linked to a Trello card. The form captures the project type, word count, target audience, tone notes, and any URLs they want me to reference. When the card moves to "In Progress," n8n pulls the form data and starts the first agent.

### Step 2: Research agent
The first agent takes the client’s brief and the reference URLs. It searches the web using Serper, pulls the top results, and summarizes them into a structured research memo: key claims, statistics, competitor angles, and source links. I read this memo before anything else is generated. If the research is thin, I add more URLs and rerun it.

### Step 3: Drafting agent
A second agent receives the research memo and the original brief. It writes a first draft in Markdown, aiming for about 80 percent of the final word count. The prompt instructs it to cite sources inline and avoid inventing statistics. Output lands in a Google Doc that I own, shared with the client only after my review.

### Step 4: Editor agent
A third agent reads the draft and the research memo side by side. It flags:
- Claims without a source
- Tone mismatches (for example, overly casual language for a B2B client)
- Repetitive phrases
- Missing sections from the brief

It returns a list of suggested edits, not a rewritten document. I apply or reject each one manually.

### Step 5: Human review and delivery
I spend roughly 30 to 45 minutes cleaning up the document, adding my own examples, and rewriting the introduction and conclusion. Then I share the Google Doc with the client and archive the Trello card.

## The numbers

Before this setup, a standard 1,500-word article or white-paper section took me about six to eight hours from brief to delivery. With the agent workflow, my hands-on time is about two to three hours per project.

I charge flat project fees, not hourly rates. For this type of work, my range is $500 to $1,400 depending on length and complexity. Because my production time dropped while my rates stayed the same, my effective hourly rate increased significantly. I currently run three to five of these projects per month through the agent pipeline, alongside custom work that does not fit the template.

## The honest limitation

Agents are confident about things that are wrong. The research agent will occasionally summarize a page incorrectly, or the drafting agent will cite a source that says the opposite of what it claims. I treat every agent output as a first
