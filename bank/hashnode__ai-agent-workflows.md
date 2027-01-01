# AI agent workflows

# Building Reliable AI Agent Workflows: My Loop-Based Approach

I stopped treating large language models like chatbots and started treating them like junior engineers who need a checklist. That shift changed how I automate repetitive work. Instead of asking a model to answer a question in one shot, I wrap it in a loop where it plans, acts, observes, and revises until the task is done.

## What an agent workflow means to me

To me, an AI agent workflow is not a single prompt. It is an orchestrated loop with four parts:

1. **Planner**: The model decides what to do next and writes it as structured JSON.
2. **Executor**: A runtime runs the chosen action—calling an API, querying a database, or running code.
3. **Observer**: The result comes back as raw text or data, not as a conversational reply.
4. **Reflector**: The model looks at the result and decides whether the task is complete, needs another tool call, or should be handed to a human.

The loop repeats until a completion condition is met or a hard cap is reached.

## My standard loop in practice

I use this exact sequence for most of my automations:

**Step 1: Parse the input.**  
I receive raw text—usually an email body, a Slack message, or a CSV row. I pass it to the model with a system prompt that forces JSON output. I set temperature to `0.2` here so the planning step stays deterministic.

**Step 2: Retrieve context.**  
If the task requires domain knowledge, I query a vector database. I use Weaviate with cosine similarity and pull the top three chunks. Each chunk is capped at 512 tokens so the context window stays tight.

**Step 3: Select and run a tool.**  
The model chooses from a fixed toolbelt I define in code. My current toolbelt includes:
- `search_knowledge_base(query: string)`
- `send_slack_message(channel: string, text: string)`
- `create_draft_email(to: string, subject: string, body: string)`
- `run_python_code(code: string)` (sandboxed, 30-second timeout)

I use LangGraph to manage state between steps. The graph persists a `messages` list and a `scratchpad` dictionary so the agent does not lose track of what it already tried.

**Step 4: Observe and reflect.**  
After the tool returns, I feed the output back to the model with a prompt like: "The previous action returned this result. Is the goal satisfied? If not, what is the next action?" I cap the loop at five iterations. If the agent hits the cap, it escalates to a human queue instead of spinning forever.

**Step 5: Final output.**  
Once the reflector marks the task complete, I format the final answer and deliver it through the original channel.

## A concrete example: support ticket triage

Here is a workflow I run for inbound support messages:

1. The agent receives a customer email.
2. It classifies urgency (low, medium, high) and extracts the product area.
3. It searches the internal knowledge base for matching error codes or FAQs.
4. It drafts a reply using the retrieved articles.
5. It checks the draft against a style guide: maximum 150 words, no jargon, includes a next step.
6. If the draft passes, it creates a Gmail draft and tags the ticket in the CRM. If it fails, it revises once and then sends to a human reviewer.

In testing, this loop resolves about 60 percent of tickets without human drafting. The remaining 40 percent need a person to approve or rewrite the final message.

## The honest trade-off

The biggest problem I hit is
