# Freelancing with AI agents

# I Freelance Using AI Agents—Here Is My Setup

I started using AI agents for freelance work after I realized I was spending more time on admin and first drafts than on client strategy. I now run a pipeline that handles intake, background research, and initial drafting before I ever open a blank document. It has let me take on two additional clients per month without raising my rates.

## What I mean by an agent

To me, an agent is not just a chatbot. It is a language model connected to tools and given permission to loop: search the web, read a file, write to a database, or send an email, then decide what to do next based on the result. I use it as a junior assistant that prepares work for my review, not as a replacement for my judgment.

## My stack

I keep the stack small so it stays maintainable.

- **Orchestration:** n8n (self-hosted) for the workflow logic.
- **Model:** A frontier LLM accessed via API, with temperature set low for drafting and slightly higher for brainstorming.
- **Search:** A web-search API so the agent can pull public background on a client’s industry.
- **Storage:** Notion for client briefs and Google Docs for final deliverables.
- **Memory:** A simple vector store containing my style guide, past successful projects, and client preferences.

Total monthly tool cost is under $100, not including the LLM API usage, which averages $30–$60 per month at my current volume.

## The workflow, step by step

**Step 1: Intake.**  
Clients fill out a short form with their goals, target audience, deliverable type, and deadline. The form writes directly to a Notion database.

**Step 2: Brief analysis.**  
When a new row appears, the agent reads the brief, compares it against my onboarding checklist, and flags anything missing—such as brand voice examples or competitor URLs. It sends me a Slack message with the gaps so I can ask the client before work begins.

**Step 3: Research.**  
The agent searches for the client’s company, their top two competitors, and recent public commentary about the industry. It saves three to five source links and a one-paragraph summary for each.

**Step 4: First draft.**  
Using the brief, the research, and my saved style guide, the agent writes a first draft in Google Docs. For writing work, it produces an outline and a full draft. For technical work, it produces a project skeleton with comments explaining each section. I instruct it to cite its sources inline.

**Step 5: Human gate.**  
I review the draft, edit for tone and accuracy, and move it to a “Ready for Client” folder. The agent does not send anything directly to a client without my approval.

## Numbers from my practice

Before agents, a standard blog post took me about five hours from brief to first draft. Now the agent produces a sourced draft in roughly forty-five minutes, and I spend another hour editing. That is a 75 percent reduction in pre-delivery time. Because of that capacity, I have added two retainer clients per month while keeping my weekly hours flat.

## One honest limitation

Agents are confident about wrong facts. I have caught an agent inventing a competitor’s pricing tier and misstating a client’s founding year. Because of that, I never send agent-generated content to a client without fact-checking every claim, and I treat the agent’s output as a rough draft rather than a finished product.

If you are considering this, start with one repeatable deliverable—such as a newsletter draft or a project audit—and build the agent around that single task before expanding to other services.
