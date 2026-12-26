# Freelancing with AI agents

# Freelancing with AI Agents: My Setup for Automating Client Work

I used to spend six hours every Monday turning client call transcripts into project briefs, task lists, and follow-up emails. It was billable work, but it felt like assembly-line admin. I built an agent that handles the first draft of that entire pipeline. I still review everything before it reaches a client, but the agent cuts my intake time from six hours to about forty-five minutes.

Here is how I did it, what I charge, and where the system breaks down.

## What I mean by an agent

A chatbot answers questions. An agent takes input, decides which tools to use, executes steps, and returns a finished artifact. In my freelance practice, the agent does not chat with clients. It works behind the scenes:

1. Receives a new client intake form submission.
2. Pulls the transcript from the discovery call.
3. Researches the client’s website and public pricing pages.
4. Drafts a project brief, a task breakdown, and a follow-up email.
5. Saves the draft to my project folder and notifies me.

The client never knows an agent was involved. They see a polished brief delivered faster than usual.

## The stack I use

I keep the stack small so I can debug it myself. My current setup runs on:

- **n8n** for workflow orchestration and API connections
- **OpenAI API** (GPT models) for reasoning and drafting
- **Supabase** for storing client records and conversation memory
- **SerpAPI** for lightweight web research
- **Google Drive** for saving final drafts

Monthly API and tooling costs run between $40 and $90 depending on volume. I factor that into my project pricing as overhead, not as a separate line item.

## A repeatable workflow: intake to brief

This is the exact sequence I use for new web development clients.

**Step 1: Trigger**
When a client submits my intake form, n8n captures the form fields: company name, project type, budget range, and call recording link.

**Step 2: Transcript processing**
I download the call recording, run it through a transcription service, and feed the text into the agent with this system prompt:

> You are a senior project manager. Convert the discovery call transcript and intake form into a structured project brief. Include: objectives, deliverables, technical constraints, timeline assumptions, and out-of-scope items. Flag any contradictions between what the client said verbally and what they wrote in the form.

**Step 3: Research**
The agent queries the client’s domain and competitor sites via SerpAPI, then summarizes their tech stack and positioning. I use this to catch claims like “we need a custom enterprise platform” when the client actually runs a five-page WordPress site.

**Step 4: Draft generation**
A second prompt turns the research and transcript into three documents:
- Project brief (Markdown)
- Task list with estimated hours
- Follow-up email template

**Step 5: Review and delivery**
The agent drops the files into a Google Drive folder named after the client and sends me a Slack message. I read the draft, fix hallucinations, and send it myself. Total agent runtime: about three minutes.

## Pricing and positioning

I do not charge by the hour for this work anymore. If a project brief used to take six hours at $100 per hour, that was $600 of admin. Now I charge a flat $1,200 for discovery and scoping. The client pays for the outcome, not my typing speed. The agent handles the first draft, but my expertise is in the review: I know which assumptions are risky, which timeline estimates are optimistic, and which client statements need clarification.

For retainer clients, I use
