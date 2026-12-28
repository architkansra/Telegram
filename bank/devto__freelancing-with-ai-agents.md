# Freelancing with AI agents

# Freelancing with AI Agents: My Actual Workflow

I hired my first AI agent to handle client intake. It did not replace me. It replaced the part of freelancing I disliked most: copying brief details from emails into spreadsheets, summarizing client calls, and formatting the same project specs over and over.

Here is how I use agents in my freelance business, the tools I pay for, and the one trade-off I accept.

## What I mean by "agent"

I do not mean a chatbot that answers questions. I mean a system that receives an input, decides which steps to take, uses tools to complete them, and returns a finished artifact. My agents write drafts, update client records, and send follow-up messages without me clicking through every step.

## My stack

- **n8n:** workflow automation and webhook receiver
- **OpenAI API:** reasoning and drafting (GPT-4 model)
- **Pinecone:** vector memory for client style guides and past work
- **Google Sheets:** client database and project tracker
- **Google Docs:** final draft delivery
- **Slack:** internal notifications when an agent needs human review

Total monthly tool cost: roughly $90.

## A real workflow: blog post production

A client submits a content brief through a Typeform. The webhook hits n8n, which starts a three-agent sequence.

**Agent 1: Brief parser.**  
It reads the form submission, extracts the topic, word count, target audience, and deadline, and writes a structured project spec into a Google Doc. It also checks the client’s folder in Pinecone for their voice guidelines and attaches them to the spec.

**Agent 2: Researcher.**  
It searches my saved knowledge base for relevant statistics, frameworks, and previous examples from that client’s industry. It outputs a bullet list of source material with citations.

**Agent 3: Draft writer.**  
It receives the spec and research, then writes a first draft in the client’s tone. It saves the draft to Google Docs and posts a Slack message to me: "Draft ready for review."

I open the document, edit for accuracy and voice, and send it to the client. The agent handles about 70 percent of the production time. I handle the final 30 percent.

## How it changed my pricing

Before agents, a standard 1,200-word article took me six hours: two hours of research, three hours of writing, one hour of formatting and admin. I charged $600 per article.

Now the same article takes me about 90 minutes total. Most of that is review and edits. Because I deliver faster, I moved to value-based pricing and charge $1,200 per article. My effective hourly rate went from $100 to roughly $800, even though the client pays more per project.

I run the same agent sequence for three to five clients per month. The marginal cost of adding another client is mostly API tokens—cents per project—not additional hours of my time.

## Step-by-step setup I recommend

1. Pick one repetitive deliverable. Do not automate your entire business at once. Choose the thing you do every week that feels like data entry.
2. Map the steps on paper. Write down exactly what a human does from client message to final file.
3. Identify decision points. Mark where you need to exercise judgment. Those stay with you. Everything else is a candidate for the agent.
4. Build the trigger. Use a form or email webhook to start the workflow automatically.
5. Build one agent at a time. Start with the parser or summarizer. Test it with real client data before connecting it to the writer.
6. Add a human review gate. Never let an agent send work directly to a client without you reading it
