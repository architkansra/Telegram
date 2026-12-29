# AI agent workflows

# Building Reliable AI Agent Workflows: A Step-by-Step Framework

The first time I chained three LLM calls together, the final output was nonsense. The model ignored constraints from step one, invented facts in step two, and formatted everything wrong in step three. I had built a chatbot, not a workflow. An agent workflow is different: each step has a defined input, a specific tool or model call, and a validation gate before the next step begins. Over the last few years, I have moved from fragile one-shot prompts to multi-step agent pipelines that run unattended. Here is the pattern I use, the tools I rely on, and the one trade-off I accept every time.

## What I mean by an agent workflow

I define an agent workflow as a directed sequence where the output of one step becomes the context or input for the next, and where the system can decide which step to run next based on intermediate results. It is not just a long prompt. It is a program that happens to use language models as nodes.

The simplest version I run has four nodes:

1. **Planner** — Breaks a user request into discrete subtasks and assigns each a confidence score.
2. **Executor** — Runs the subtask using a tool (search, calculator, database query, API call).
3. **Verifier** — Checks the executor output against a schema or source of truth.
4. **Assembler** — Combines verified outputs into the final answer.

If the verifier fails, the workflow loops back to the executor with a corrected prompt, up to three times. If it still fails, it escalates to a human review queue.

## A concrete pipeline I have deployed

I use this structure for a research-to-draft pipeline that turns a topic into a sourced outline.

**Step 1: Query decomposition.**  
I send the user topic to a model with temperature set to 0.2 and a strict JSON schema. The model returns three to five search queries and a list of entities to track. I validate the JSON with Pydantic before proceeding. If validation fails, I retry once with a repaired system prompt.

**Step 2: Parallel retrieval.**  
Each search query runs through a search API (I have used Tavily and Serper interchangeably) with a ten-second timeout. Results are truncated to the first 1,500 characters per snippet to control token usage. I run these calls in parallel using asyncio in Python.

**Step 3: Source summarization.**  
Each snippet goes to a summarization model with instructions to extract only facts relevant to the original topic and to cite the source URL. Temperature is 0.3. Output is capped at 300 words per source.

**Step 4: Cross-verification.**  
A second model pass compares claims across summaries. Contradictory statements are flagged. If a claim appears in only one source and cannot be verified, it is marked "unverified" rather than included as fact.

**Step 5: Outline assembly.**  
The verified facts are fed into a final model call that generates a markdown outline with headings, bullet points, and inline citations. I run this through a markdown parser to ensure valid syntax before saving.

Total model calls per run: six to ten. Total time: twenty to sixty seconds, depending on search latency.

## Tools and infrastructure I actually use

- **Orchestration:** LangGraph for stateful, cyclic workflows. I prefer it over linear chains because it lets me build retry loops and conditional edges natively.
- **Model access:** OpenAI-compatible API endpoints. I switch models per node—cheaper, faster models for extraction; more capable models for planning and assembly.
- **Validation:** Pydantic models for every structured output. If the model returns invalid JSON, the workflow does not crash; it triggers
