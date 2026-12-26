# Agent pipelines

# Building Reliable Agent Pipelines: A Practical Guide to Orchestration

When I first started building AI agents, I treated them like magic boxes. You feed them a prompt, and out comes a perfect answer. But in production, that magic often breaks. An agent might hallucinate a file path, forget the context from three steps ago, or fail to parse a JSON response correctly. That’s when I stopped thinking about single prompts and started building **agent pipelines**.

An agent pipeline is simply a sequence of steps where one AI (or code) action feeds into the next. It’s not just a chatbot; it’s a workflow. Think of it like an assembly line: Step 1 extracts data, Step 2 validates it, Step 3 formats it, and Step 4 sends it to a database. If one step fails, the pipeline stops or retries. This reliability is what separates a toy project from a tool you can actually use.

Here is how I build these pipelines, the tools I use, and the one major trade-off you need to accept.

## The Core Structure: Chain of Thought as Code

The most common mistake is trying to do everything in one massive prompt. Instead, I break the task into discrete functions. Each function has a single responsibility.

For example, if I’m building a research agent, the pipeline looks like this:

1.  **Input Parser:** Takes a raw user query and extracts key entities (dates, names, topics).
2.  **Search Agent:** Uses those entities to query a search API.
3.  **Summarizer:** Reads the search results and extracts only relevant facts.
4.  **Formatter:** Converts those facts into a specific JSON structure or markdown report.

I use **LangChain** or **LlamaIndex** to orchestrate this. They provide the "chain" logic that passes the output of one step as the input to the next. However, I don’t rely on them for the heavy lifting. I write custom Python functions for the specific logic.

### Step 1: Input Validation
Before any AI touches the data, I validate the input. If a user asks for "sales data for Q3 2023," I parse that into a structured object: `{ quarter: 3, year: 2023 }`. This reduces the chance of the AI misinterpreting the date. I use regular expressions or simple parsing libraries for this. It’s cheap and fast.

### Step 2: The Search Step
This is where the AI adds value. I pass the structured query to a search tool (like Tavily or SerpAPI). The AI doesn’t just search; it constructs the query. For example, it might add filters like "site:blog.com" or exclude certain terms. I set a temperature of 0.2 here. I don’t want creativity; I want precision.

### Step 3: Filtering and Summarization
The search results come back as raw text. This is where pipelines shine. I don’t just dump the text into the final answer. I pass it through a "filter" step. I ask the AI: "Does this text contain the specific data points we need?" If yes, extract them. If no, discard it. This reduces noise and costs.

### Step 4: Output Formatting
Finally, I format the data. If the pipeline is part of a larger system, it might need to output JSON. If it’s for a human, it might need a markdown report. I use a strict schema (like Pydantic) to ensure the output is always valid. If the AI fails to match the schema, the pipeline retries the step.

## The Tools: LangGraph and Custom Loops

While LangChain is great for simple chains, I’ve moved toward **LangGraph** for more complex pipelines. LangGraph allows for cycles. This means an agent can make a decision, take an action, and then decide whether to stop or loop back for more information.

For example, if the search results are inconclusive, the agent can decide to search again with different keywords. This self-correction is crucial for reliability.

I also use **Docker** to containerize each step. This isolates the dependencies. If the search API changes its library requirements, it doesn’t break the summarization step. It’s overkill for small projects, but for production, it’s essential.

## The Trade-Off: Latency and Cost

Here is the honest limitation: **Agent pipelines are slower and more expensive than single prompts.**

Each step in the pipeline requires a separate API call. If you have five steps, you’re making five calls. This adds latency. A simple query might take 2 seconds. A pipeline might take 10-15 seconds. Users notice this. They might think the system is broken.

To mitigate this, I use **caching**. If the same query comes in twice, I return the cached result. I also use **parallel processing** where possible. For example, if I need to search for three different topics, I run those searches simultaneously, not sequentially.

But the cost is real. You’re paying for more tokens. You’re paying for more API calls. You’re paying for more compute. Is it worth it? Yes, if the accuracy gain is significant. A single hallucinated fact in a financial report can cost thousands. A pipeline that catches that error is worth the extra $0.05 in API costs.

## Conclusion

Building agent pipelines is about replacing magic with mechanics. It’s about breaking down complex tasks into small, testable steps. It’s about validating input, filtering output, and handling errors gracefully.

Start small. Build a two-step pipeline: one for extraction, one for formatting. Test it thoroughly. Then add complexity. Don’t try to build a general-purpose agent from day one. Build a pipeline that does one thing well, and then chain those pipelines together. That’s how you build systems that last.
