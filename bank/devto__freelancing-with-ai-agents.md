# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and Where I Draw the Line

The first time I let an AI agent write a client deliverable, it sent a spreadsheet with three columns of invented data. I caught it before the client did, but it taught me the boundary I still use: agents draft, I decide.

I freelance as a technical consultant, mostly doing small web projects, lead-list enrichment, and SEO content briefs. About a year ago I started integrating AI agents into the repetitive parts of that work. I use agent frameworks such as CrewAI, AutoGen, and LangChain to chain together LLM calls with tools like web search, CSV writers, and API clients. The setup is not magic; it is basically a script that plans steps, executes them, and hands me a result.

Here is how I use them, what I charge, and where I stop.

## 1. I only delegate narrow, verifiable tasks

Agents are bad at open-ended strategy. They are good at tasks where I can check the output in under ten minutes.

I delegate:
- Building a first draft of an SEO content brief from a keyword and three competitor URLs
- Enriching a lead list: taking a list of company domains and finding contact pages, tech stack hints, and a one-line pitch angle
- Scaffolding boilerplate code for a small React or Python project (folder structure, README, basic API routes)

I do not delegate:
- Client communication
- Final architectural decisions
- Anything involving private credentials or unpublished client data

## 2. My agent workflow in four steps

**Step 1: Write a tight system prompt.**  
I give the agent a role, a tool inventory, and a strict output format. For a lead-list agent, the prompt says: "Return a CSV with exactly these columns: domain, contact_url, detected_cms, pitch_angle. Do not invent emails. If you cannot verify a field, leave it blank."

**Step 2: Give it tools, not autonomy.**  
I connect the agent to a search API, a CSV writer, and sometimes a headless browser. It can look things up and write files. It cannot send emails, charge credit cards, or push to a client's GitHub repository without my approval.

**Step 3: Run it in a sandbox first.**  
I execute the agent locally or in a staging environment and inspect every output row. If the agent hallucinates a contact page, I fix the prompt or remove that source from its tool set.

**Step 4: Human checkpoint before delivery.**  
I read every line the agent produces. I rephrase the pitch angles. I verify the URLs. Then I deliver the file under my own name.

## 3. What the numbers look like

A lead list of 50 companies used to take me about four hours of manual searching and spreadsheet formatting. With the agent, the first draft takes roughly 40 minutes to generate and about 25 minutes to review. That is a fivefold reduction in production time.

Because I bill flat project fees rather than hourly rates, that saved time stays in my margin. I do not charge less because an agent helped; I charge for the outcome. A lead-list project that I previously quoted at $300 still quotes at $300, but my effective hourly rate goes up.

For code scaffolding, an agent can generate a starter repository in minutes. I still spend an hour or two reviewing dependencies, security headers, and connection strings before showing it to a client.

## 4. The honest limitation

The trade-off is that I spend nearly as much time reviewing and correcting agent output as I would spend doing some of the work manually from scratch. Agents are confidently wrong in subtle ways—a broken API endpoint, a outdated CMS fingerprint, a keyword stuffed into the wrong heading. If I
