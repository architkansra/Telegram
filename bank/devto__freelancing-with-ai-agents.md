# Freelancing with AI agents

# Freelancing with AI Agents: My Actual Workflow

I started using AI agents for client work after I missed a deadline on a content project. I was doing all the research, outlining, and drafting myself, and the administrative overhead was eating my billable hours. I built a small agent system that now handles the repetitive parts of my freelance workflow. I still do the client-facing work and final quality control, but the agents do the first pass.

By agent I mean an LLM wrapped in a loop that can use tools—search, database lookup, file writing—without me clicking "continue" after every paragraph.

Here is the stack I run:

- **n8n** for orchestrating the workflow
- **Anthropic Claude** via API as the model
- **Serper.dev** for web search
- **Supabase** for storing project context and client briefs
- **GitHub** for version-controlling agent prompts

My typical project flow looks like this.

## Step 1: Client intake

When a client submits a brief through Typeform, n8n creates a project row in Supabase and drops the brief into a shared folder. I review it manually to confirm scope, then trigger the first agent.

## Step 2: Research agent

I give the agent the project brief and a list of constraints: target word count, tone, and any forbidden topics. The agent queries Serper.dev, pulls the top results, and writes a source summary with citations. It saves that summary back to Supabase.

This step used to take me two to three hours. The agent finishes it in about twenty minutes. I still read every source it pulls before I approve the summary.

## Step 3: Outline and drafting agent

Once I approve the research, a second agent builds a detailed outline. It checks the outline against the client brief for gaps, then writes a first draft section by section. After each section, it saves the text to a GitHub repository so I have version history.

I review the draft in a code editor, not a chat window. I make structural edits, cut fluff, and rewrite anything that sounds generic. The agent’s draft usually covers about 60 to 70 percent of the final piece.

## Step 4: Review agent

Before I send anything to the client, I run a third agent over the draft. Its only job is fact-checking against the research summary and flagging unsupported claims. It outputs a list of issues, which I fix manually.

## Step 5: Delivery

I export the final document from GitHub, convert it to the client’s preferred format, and send it through email. I do not let agents send client messages directly.

## Pricing changed because the work changed

I used to bill hourly. Now I bill per project because the agent handles the time-intensive research and first draft. If I charged by the hour, I would be penalizing myself for being faster.

For a 1,500-word B2B article, I used to quote $600 and spend eight hours on it. Now I quote $900, spend about three hours on review and edits, and deliver in two days instead of five. Clients pay for the outcome, not my keystrokes.

## The honest trade-off

The agents save time on the first 80 percent of a project, but the last 20 percent still requires me. I spend as much time editing agent output as I used to spend writing from scratch on some jobs. There is also an upfront cost: building and debugging the agent workflow took me roughly forty hours before I trusted it with a paying client. If you only take one or two projects a month, the setup may not pay off.

## What I would tell a freelancer starting out

Pick one repeatable task in your workflow—research, transcription, first-d
