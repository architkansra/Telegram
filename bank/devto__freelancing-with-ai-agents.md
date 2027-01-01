# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow Setup

I hit a ceiling when I was manually copying data between client spreadsheets, email drafts, and project briefs. The work was repetitive, the margins were thin, and I could only take on so many clients before my inbox became unmanageable. I started building AI agents to handle the intake and research parts of my freelance process, and now I run most of my client onboarding through autonomous loops instead of manual copy-paste.

Here is how I set it up, what I charge, and where the system still breaks down.

## What I mean by an agent

I do not mean a chatbot that answers questions in a sidebar. I mean a multi-step program that receives an input, decides what to do, uses tools to gather information, writes a deliverable, and flags exceptions for my review. The agent has access to an API, a scratchpad for memory, and a set of rules that tell it when to stop and ask me.

## My stack

I keep the stack simple so it survives tool changes:

- **Orchestration:** n8n or Make for connecting triggers and steps
- **Reasoning:** An LLM API with a system prompt and JSON output mode
- **Browsing:** Playwright or Puppeteer for reading public client pages
- **Storage:** Google Drive or Airtable for saving final deliverables
- **Notifications:** Slack or email when an agent needs human review

## The workflow I run for every new client

When a client fills out my intake form, the following sequence starts automatically:

1. **Ingestion agent.** Reads the form submission and extracts the client’s website, industry, and stated goals. It saves these into a short-lived project record.
2. **Research agent.** Visits the client’s homepage and two linked pages. It pulls the value proposition, pricing structure, and contact information. It writes the findings into a structured summary.
3. **Drafting agent.** Receives the research summary and my service template. It writes a project proposal, a scope of work, and three possible timelines. It outputs everything in Markdown.
4. **Review agent.** Compares the draft against my brand guidelines and checks for placeholder text or unsupported claims. If it finds an issue, it pauses and messages me. If it passes, it saves the draft to my Drive folder and emails me a link.

I review the output before the client ever sees it. The entire loop takes about eight minutes. Doing the same intake manually used to take me ninety minutes.

## Numbers I track

I bill per project, not per hour, so time saved goes directly to margin. Across three active clients, I run roughly twelve agent flows per week. That frees up about ten hours that I either use for higher-value work or use to take on one additional small project each month.

My setup cost was under one hundred dollars in API credits and automation platform fees during the first month. After that, the marginal cost per client intake is a few cents.

## One honest limitation

The agents hallucinate client-specific context if I do not give them a strict schema. If the research agent misreads a pricing page, the drafting agent will confidently build a proposal around the wrong number. I spend about fifteen minutes auditing every agent output before delivery. I have not found a way to eliminate that review step without risking errors reaching the client.

## What I would do differently

If I were starting over, I would build one agent for a single repetitive task instead of trying to automate the whole pipeline at once. Debugging a five-agent loop is harder than fixing a single broken step, and the first version of my full pipeline failed twice because one agent passed malformed JSON to the next.

Agents will not replace your judgment, but they can handle the structure around it. If you are
