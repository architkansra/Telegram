# Freelancing with AI agents

# How I Use AI Agents to Freelance Without Burning Out

For years, I thought "AI" in freelancing meant using ChatGPT to write blog posts or generate images. That was the first wave. But the real shift happened when I started treating AI not as a tool I *used*, but as a team I *managed*.

I don’t just prompt an LLM anymore. I build agents.

An AI agent is different from a standard chatbot. A chatbot waits for you to speak. An agent has a goal, can use tools (like a browser, a calculator, or an API), and can take multiple steps to reach that goal without constant human intervention.

Here is exactly how I structure my freelance workflow using agents, the specific tools I rely on, and the one trade-off that catches everyone off guard.

## The Workflow: From Client Request to Delivery

Let’s say a client needs 50 product descriptions for their e-commerce store, optimized for SEO, with specific keyword density and tone.

### Step 1: The Orchestrator
I don’t paste 50 prompts into a chat window. I use an orchestration platform like **n8n** or **Make.com** (or a custom Python script using the LangChain framework if I need fine-grained control).

I create a single "master agent" whose job is only to manage the process. This agent doesn’t write the content; it delegates.

### Step 2: The Specialist Agents
I break the task into three distinct agents, each with a specific role and set of tools:

1.  **The Researcher Agent:**
    *   **Tool:** A web search API (like SerpApi) and a document reader.
    *   **Task:** It scrapes the client’s competitor sites and extracts the top 10 performing keywords and tone patterns. It outputs a structured JSON file with keywords and tone guidelines.

2.  **The Writer Agent:**
    *   **Tool:** An LLM with a strict system prompt.
    *   **Task:** It takes the JSON from the Researcher and generates the draft. It doesn’t just write; it checks its own output against a "quality checklist" (e.g., "Is the keyword density between 1-2%? Is the tone conversational?"). If it fails, it rewrites.

3.  **The Editor Agent:**
    *   **Tool:** A grammar checker API and a style guide parser.
    *   **Task:** It reviews the Writer’s output, fixes minor errors, and formats the final text into the client’s required HTML or Markdown structure.

### Step 3: Human-in-the-Loop Verification
This is crucial. I don’t trust the agents 100%. I set up a workflow where the final output is sent to my email or a Slack channel for a quick scan. I only step in if the tone feels off or if a specific brand nuance is missed.

## Why This Beats Manual Prompting

1.  **Consistency:** The Researcher Agent uses the same search parameters every time. The Writer Agent follows the same style guide. You don’t get the "good day/bad day" variance of a human writer or a single LLM session.
2.  **Scalability:** I can run 50 instances of this workflow in parallel. What used to take me 10 hours now takes 20 minutes of setup and 5 minutes of review.
3.  **Auditability:** Because each agent logs its steps, I can see exactly why a description was written a certain way. If a client complains, I can trace the decision back to the Researcher’s data.

## The Tools I Use

*   **Orchestration:** n8n (self-hosted for privacy and cost control) or Make.com (for quick setups).
*   **LLM Backend:** OpenAI’s GPT-4o for complex reasoning, or Mistral 7B for cheaper, faster tasks if accuracy allows.
*   **Memory:** I use a simple vector database (like Pinecone or Supabase) to store client-specific style guides so the agents "remember" preferences across projects.
*   **Output Formatting:** Jinja2 templates for consistent HTML/Markdown generation.

## The Honest Limitation: Context Window Drift

Here’s the trade-off that trips people up: **Context window drift.**

When you chain multiple agents together, the output of Agent A becomes the input for Agent B. If Agent A outputs 2,000 words of research, and Agent B has a limited context window, it might "forget" the most important details by the time it finishes processing.

I solve this by **summarizing** between steps. The Researcher Agent doesn’t pass raw text; it passes a structured summary (JSON) of the key findings. This keeps the context window clean and focused. But you have to design your agents to be "lossy" in a controlled way. If you pass too much raw data, you lose precision. If you pass too little, you lose nuance.

Finding that balance is the skill. It’s not about using the biggest model; it’s about designing the tightest pipeline.

## Getting Started

You don’t need to be a developer. Start small:

1.  Pick one repetitive task (e.g., writing weekly newsletter intros).
2.  Build a simple agent that fetches the topic, generates 3 options, and picks the best one based on a simple score.
3.  Add a human review step.
4.  Scale to more complex tasks only after the basic pipeline is stable.

AI agents aren’t replacing freelancers. They’re replacing the *drudgery* of freelancing. The value is no longer in typing the words; it’s in designing the system that produces them. And that’s a skill that will pay dividends for years to come.
