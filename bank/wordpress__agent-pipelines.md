# Agent pipelines

# Building Reliable Agent Pipelines: A Practical Guide to Orchestration

When I first started building AI agents, I treated them like single-shot queries. You ask a question, you get an answer. It works fine for a chatbot, but it falls apart when you need to actually *do* something—like reading a PDF, extracting data, and then updating a database. That’s where agent pipelines come in.

An agent pipeline is simply a sequence of steps where one AI task hands off context to the next. Think of it less like a conversation and more like an assembly line. Each station has a specific job, and the output of one becomes the input for the next. This structure is crucial because it allows you to isolate failures, manage context windows more efficiently, and apply different models or tools to different parts of the problem.

Here is how I structure a robust agent pipeline, the tools I use, and the one major trade-off you need to accept.

## The Core Structure: Chain of Thought as Code

The most common mistake beginners make is trying to fit the entire logic of an agent into a single prompt. It gets messy, expensive, and hard to debug. Instead, I break the process into distinct stages.

A typical pipeline looks like this:

1.  **Ingestion/Retrieval:** The agent finds the relevant information.
2.  **Extraction/Transformation:** The agent processes that information into a structured format (like JSON).
3.  **Action/Execution:** The agent performs an action based on that data (e.g., sending an email, updating a CRM).
4.  **Verification:** A secondary check ensures the action was completed correctly.

### Step 1: Retrieval with Precision

I don’t just dump a whole document into the context window. I use a retrieval-augmented generation (RAG) approach. I store documents in a vector database like **Pinecone** or **ChromaDB**. When a user query comes in, the agent first converts the query into an embedding and searches for the most relevant chunks of text.

I use **LangChain** or **LlamaIndex** to orchestrate this. These frameworks handle the heavy lifting of chunking, embedding, and similarity search. I find that using a hybrid search—combining vector similarity with keyword matching (BM25)—yields significantly better results than vector search alone, especially for technical documents.

### Step 2: Structured Extraction

Once the relevant text is retrieved, the agent needs to understand it. I don’t ask the LLM to "summarize." I ask it to extract specific fields. This is where **function calling** or **structured output** becomes critical.

I define a strict JSON schema. For example, if I’m processing an invoice, the schema might look like this:

```json
{
  "invoice_number": "string",
  "date": "YYYY-MM-DD",
  "total_amount": "number",
  "vendor": "string"
}
```

By forcing the LLM to output valid JSON, I can programmatically validate the result before moving to the next step. If the JSON is malformed, the pipeline can retry the extraction with a more specific prompt, rather than crashing the entire process.

### Step 3: Action Execution

Now that I have structured data, I can trigger actions. This is where the "agent" part of the pipeline shines. I use tools like **Twilio** for SMS, **SendGrid** for emails, or **PostgreSQL** for database updates.

I wrap these tools in simple Python functions. The LLM doesn’t execute the code; it decides *which* function to call and with *what* arguments. This separation of concerns is vital. The LLM is the brain; the code is the hands.

For example, if the extraction step identifies a high-value invoice, the agent might trigger a function that sends a Slack notification to the finance team. If the amount is low, it might just log it to a spreadsheet.

### Step 4: Verification and Feedback

The most overlooked step is verification. After the agent performs an action, I often add a final step where the agent reads the result of that action. Did the email actually send? Did the database update?

I use a simple "critic" agent. This agent reviews the output of the previous step and checks for errors. If the verification fails, the pipeline loops back to the extraction or action step. This self-correcting mechanism dramatically improves reliability.

## The Tools I Use

*   **LangChain:** For orchestrating the chain of steps and managing tool definitions.
*   **Pinecone:** For vector storage and retrieval.
*   **FastAPI:** To expose my agent’s endpoints as REST APIs, making it easy to integrate with other systems.
*   **Pydantic:** For robust data validation and JSON schema generation.

## The Trade-Off: Latency vs. Accuracy

The biggest trade-off with agent pipelines is latency. Because you are making multiple LLM calls and potentially querying a database for each step, the response time can be significantly higher than a single-shot query.

A simple chat response might take 2 seconds. A complex pipeline with retrieval, extraction, action, and verification might take 10–15 seconds.

To mitigate this, I use asynchronous programming (async/await) in Python to run independent steps in parallel. For example, while the agent is extracting data, it can simultaneously fetch related metadata from the database. I also cache frequent retrievals to avoid redundant database hits.

## Conclusion

Agent pipelines turn AI from a novelty into a utility. By breaking down complex tasks into smaller, verifiable steps, you create systems that are easier to debug, more reliable, and easier to scale. The key is to keep each step simple and focused, and to let the pipeline handle the complexity of coordination.

Start small. Build a pipeline that retrieves a document, extracts one piece of data, and saves it to a file. Once that works reliably, add complexity. Don’t try to build the entire assembly line in one go.
