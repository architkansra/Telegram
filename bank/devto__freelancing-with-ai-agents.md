# Freelancing with AI agents

# Freelancing with AI Agents: My Client Workflow

I run a freelance service that produces SEO content briefs for marketing clients. For a long time, I did the research manually: searching for target keywords, reading the top-ranking pages, noting headings and word counts, and assembling everything into a Google Doc. A single brief took me four to five hours. I charged $350 per brief, which meant my effective hourly rate was low and I could only take on a few clients at a time.

Now I use AI agents to handle the research and drafting, while I handle the strategy and quality control. The same brief takes me about 45 minutes of review time, and my API costs run between $2.50 and $4.00 per project.

Here is the exact workflow I use.

## The stack I use

I keep the toolset small and replaceable. If one service changes its pricing or shuts down, I can swap it without rebuilding the whole system.

- **Client intake:** Typeform connected to Airtable
- **Workflow automation:** n8n (self-hosted)
- **Language models:** OpenAI API and Anthropic API, depending on the task
- **Web search:** Serper API for Google search results
- **Vector storage:** ChromaDB for storing client style guides and past briefs
- **Agent framework:** CrewAI for orchestrating multiple agents with different roles
- **Delivery:** Google Docs via API, plus a PDF export sent by email

## The agent roles

I do not use one generic chatbot. I run a small crew of agents, each with a specific job.

**Research agent:** Takes the client’s target keyword and pulls the top 10 search results. It scrapes the visible text from each page and extracts the main headings, word count, and recurring subtopics.

**Briefing agent:** Reads the research output and the client’s style guide stored in ChromaDB. It drafts a content outline with suggested headings, target word count, internal linking opportunities, and a list of questions the article should answer.

**QA agent:** Checks the draft brief against a checklist: Does every heading map to a competitor heading or a gap? Is the tone consistent with the style guide? Are there any unsupported claims?

After the agents finish, I open the document, make edits, and send it to the client. I never send agent output directly to a client without reading it first.

## Step-by-step process

1. **Client submits intake.** The client fills out a Typeform with their target keyword, audience description, brand voice notes, and any URLs they want me to reference. The response lands in Airtable.

2. **Automation triggers.** When a new row appears in Airtable, n8n starts the workflow. It passes the keyword and brand notes to the research agent.

3. **Research runs.** The research agent queries Serper, scrapes the top results, and saves summaries to ChromaDB. This takes about three to five minutes.

4. **Brief drafts.** The briefing agent pulls the research summaries and the client’s past briefs from ChromaDB for style matching. It generates a markdown document.

5. **QA runs.** The QA agent flags missing sections or tone mismatches. n8n writes the flagged items into a comment thread in Airtable so I can see them before I open the doc.

6. **Human review.** I open the Google Doc, accept or reject the agent’s suggestions, add strategic context the agents cannot know (such as upcoming product launches), and export a PDF.

7. **Delivery.** I email the PDF to the client and archive the Airtable record.

## Pricing and margins

I charge $500 per brief now, up from $350 when I did everything manually.
