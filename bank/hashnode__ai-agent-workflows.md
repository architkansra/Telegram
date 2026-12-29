# AI agent workflows

# Building AI Agent Workflows That Run Without Me

The first agent I built sent four hundred emails to the wrong list because I gave it a calendar tool and no guardrail. It reasoned perfectly, logged every step, and still failed because I confused "can act" with "should act." After that, I stopped treating agents like chatbots and started treating them like unattended services.

An AI agent workflow is a loop. A large language model receives a goal, selects a tool from a defined set, executes it, reads the output, and decides whether to continue or stop. The loop repeats until a completion condition is met or a hard limit is hit. That loop is the difference between a prompt that answers a question and a system that does work.

## The stack I use

I write these in Python and run them inside Docker containers so the environment does not drift between my laptop and the server. For orchestration, I have used LangChain, CrewAI, and AutoGen at different times. They all solve the same problem: connecting an LLM to external tools without hardcoding every if/else branch.

For memory, I use Postgres with pgvector or Chroma, depending on whether the project already runs Postgres. For the model, I route through an API provider. I keep the model choice separate from the workflow logic so I can swap providers without rewriting the agent.

The tools I expose to the agent are narrow. I do not give it "internet access." I give it `search_web(query)`, `read_database(sql)`, `send_email(to, subject, body)`, and `write_file(path, content)`. Each tool returns structured text, not raw HTML or binary blobs, so the model can parse it reliably.

## A concrete workflow: vetting inbound leads

Here is a workflow I run to process new leads from a form submission. The goal is to decide whether a lead is worth a sales call, enrich the record, and log the outcome.

**Step 1: Ingest and normalize**
A webhook receives the form payload. I validate the email format, strip whitespace, and write the raw record to a `leads` table with status `pending`. This step takes under two seconds and never involves the LLM.

**Step 2: Decompose the goal**
The agent receives a system prompt: "You are a lead qualification agent. You have access to a web search tool and a CRM lookup tool. Your output must be one of: qualified, unqualified, or needs_review, with a confidence score from 0 to 100." I set temperature to 0.1 here because I want deterministic reasoning, not creativity.

**Step 3: Tool execution loop**
The agent can call up to ten tools per run. Each call has a sixty-second timeout. If a tool fails, the agent gets one retry with the error message appended to the context. If it fails twice, the workflow escalates to a human queue and stops.

Typical sequence:
1. `crm_lookup(email)` — check if the lead exists.
2. `search_web(company_name + " funding")` — enrich context.
3. `search_web(company_name + " layoffs")` — risk check.
4. `write_file(path, summary)` — persist the research note.

**Step 4: Critique and revise**
Before finalizing, the agent runs a self-critique prompt: "Review your planned classification. Did you use evidence from the tool outputs, or did you assume? If you assumed, revise." I added this step after an agent classified a lead as "qualified" based solely on a job title it invented. The critique step catches about 20 percent of reasoning errors in my logs.

**Step 5: Output and notification**
The agent writes the classification, confidence score, and reasoning trace to the `leads`
