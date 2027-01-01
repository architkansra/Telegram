# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Workflow

I started outsourcing parts of my freelance work to AI agents because I hit a ceiling on how many client projects I could handle alone. The turning point was a competitor research project that took me twenty hours of manual searching, copying, and formatting. I rebuilt that same process with agents, and now I deliver similar reports in under three hours while keeping my margins intact.

Here is the system I use, the tools I rely on, and the one trade-off I accept.

## What I mean by AI agents

I do not mean a chatbot that answers questions in a sidebar. I mean autonomous loops that can plan subtasks, call external tools, write files, and hand work back to me for review. An agent for my freelance business looks like this:

- It receives a project brief from a client.
- It decomposes the brief into research tasks.
- It searches the web, scrapes public pages, and saves structured notes.
- It drafts a deliverable document.
- It pauses and waits for me to approve or edit before anything goes to the client.

## My current stack

I keep the stack small so I do not spend more time maintaining tools than doing billable work.

- **Orchestration:** LangGraph or CrewAI. Either works for chaining agents together; I picked one and stuck with it to avoid context-switching.
- **Language models:** I route simple tasks to a cheaper model and complex reasoning to a more expensive one. This keeps API costs under control.
- **Search and data:** A web search API plus a lightweight scraper. I only pull from public sources to avoid legal gray areas.
- **Storage:** Airtable or Notion for raw research notes; Google Docs for final deliverables.
- **Client intake:** A simple form that captures domain, target competitors, and required output format.
- **Payments:** Stripe invoices sent after delivery.

## The workflow I follow for every project

### Step 1: Define the scope before building anything

I write down exactly what the client receives. For a competitor research report, that means:

- Three to five competitor names
- Pricing tiers for each competitor
- Top three customer complaints from public reviews
- A one-page summary with my recommendation

If the client cannot articulate this, I do not start the agent build. I charge a fixed fee per report rather than hourly, so scope creep kills profitability.

### Step 2: Build the agent team

I use three agents in sequence.

**Agent 1: The Planner**
It reads the client brief and outputs a JSON task list. Example tasks: find competitor URLs, locate pricing pages, locate review sites, extract feature lists.

**Agent 2: The Researcher**
It executes each task using the search tool. It saves raw snippets and source URLs into my database. I set a hard limit of ten searches per project so costs do not spiral.

**Agent 3: The Writer**
It pulls the saved notes and drafts the report in my house style. It includes citations to source URLs so I can verify claims quickly.

### Step 3: Human-in-the-loop review

I never send agent output directly to a client. I read every draft, check the math on pricing tables, and rewrite at least one paragraph per section. This takes thirty to forty minutes. It is the difference between a deliverable that looks professional and one that contains hallucinated pricing or broken links.

### Step 4: Delivery and feedback

I export the document as a PDF, send it through Stripe with an invoice, and ask the client for one round of revisions. If they want changes, I feed the feedback back into the planner agent and rerun the relevant section rather than rebuilding from scratch.

## Numbers that matter

- **Time per report:** Down from twenty hours to about three hours, including review.
