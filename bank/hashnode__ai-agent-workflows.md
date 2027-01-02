# AI agent workflows

# Building Reliable AI Agent Workflows: A Practical Framework

I spent three hours watching an agent loop itself into a $12 API bill without producing a single usable output. It kept searching the same website, parsing the same paragraph, and writing the same flawed summary over and over. That experience taught me the difference between a prompt chain and an actual agent workflow: autonomy without guardrails is just expensive randomness.

An AI agent workflow is a system where a large language model decides which tools to call, in what order, and whether the result is good enough to stop. Unlike a static pipeline, the agent can retry, pivot, or ask for human input based on what it finds. I have run these in production for lead enrichment, content repurposing, and support ticket triage. Below is the framework I use, with the tools and numbers I actually track.

## The four primitives I build around

Every agent workflow I ship contains four pieces, even if they live in the same script:

1. **Planner** – The LLM that reads the goal and lists the steps. I give it a strict output format (JSON) so the next stage can parse it without guessing.
2. **Executor** – The runtime that calls tools: web search, database queries, email APIs, or scrapers. I limit each executor to three retry attempts per tool call before it hands off or fails.
3. **Memory** – Short-term context for the current task (usually the last 4–6 messages) and long-term storage for facts I want to reuse (stored in Postgres with pgvector or Pinecone, depending on scale).
4. **Critic** – A second LLM prompt, or sometimes a simple regex check, that judges whether the output meets the success criteria before the workflow ends.

If any of these four is missing, the agent tends to hallucinate a path forward and burn tokens going nowhere.

## A concrete workflow: inbound lead enrichment

Here is a workflow I run weekly. It takes a form submission, researches the company, scores the lead, and drafts outreach—without a human touching it until the final approval step.

**Step 1: Trigger.** A webhook receives a name, email, and company domain.

**Step 2: Search.** The agent queries a search API for the domain and pulls the top three results. I cap this at 10 search results total to control cost.

**Step 3: Scrape.** It fetches the homepage and the "About" page using a headless browser. It extracts text and saves it to short-term memory.

**Step 4: Score.** An LLM reads the scraped text and scores the lead from 0 to 100 against my ideal customer profile. The prompt forces it to cite evidence from the text for every point.

**Step 5: Branch.**  
- Score above 70: draft a personalized email.  
- Score below 70: log to a Google Sheet and stop.  
- Score between 50 and 70: flag for manual review in Slack.

**Step 6: Human gate.** The draft email sits in a review queue. No email sends automatically. I click approve or reject.

**Numbers I watch:**  
- Average cost per lead: roughly $0.02–$0.05 in API calls.  
- End-to-end time: about 90 seconds for high-scoring leads.  
- Maximum tool calls per run: 12. If the agent hits that, it aborts.

## The stack I actually use

I do not chase new frameworks every month. My current stack is:

- **Orchestration:** LangGraph or CrewAI, depending on whether I need fine-grained state machines (LangGraph) or role-based agent teams (CrewAI).
- **Reasoning model:**
