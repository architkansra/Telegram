# AI agent workflows

# Building Reliable AI Agent Workflows: A Practitioner’s Guide to Orchestration

When I first started building AI agents, I treated them like simple chatbots with a memory. I’d pass a prompt, get a response, and call it a day. It worked for simple tasks, but as soon as I tried to automate complex business logic—like processing an invoice, verifying the data against a database, and then triggering a payment workflow—the system collapsed. The LLM would hallucinate a step, miss a required field, or get stuck in an infinite loop of self-correction.

The shift from "chatbot" to "agent workflow" isn’t just about adding more prompts. It’s about architecture. It’s about creating a deterministic path for non-deterministic outputs. Here is how I structure agent workflows to make them reliable, testable, and actually useful in production.

## 1. The Core Philosophy: Separation of Concerns

The biggest mistake beginners make is letting the LLM do everything. It tries to reason, plan, execute code, and format the output all in one go. This is fragile.

I break workflows into three distinct layers:

1.  **The Planner (Orchestrator):** Decides *what* needs to be done. It doesn’t execute; it creates a task list.
2.  **The Executor (Worker):** Performs a single, specific action (e.g., "query SQL," "call API," "summarize text").
3.  **The Router (Controller):** Decides *which* executor to use based on the user’s intent or the planner’s output.

This separation allows you to swap out the LLM for the planner without breaking the execution logic, and vice versa.

## 2. Step-by-Step Workflow Construction

### Step 1: Define the State Machine

Before writing any code, map out the states your agent can be in. An agent workflow is essentially a finite state machine.

*   **Initial State:** User input received.
*   **Parsing State:** Extract entities and intent.
*   **Execution State:** Call tools/APIs.
*   **Validation State:** Check if the output meets criteria.
*   **Final State:** Return result to user.

If an execution fails, the agent doesn’t just crash; it transitions to a `Retry` or `Error` state. This is crucial for resilience.

### Step 2: Implement Tool Use with Strict Schemas

LLMs are bad at guessing JSON structures. They are good at following instructions. When your agent needs to interact with external systems (databases, APIs, file systems), define strict JSON schemas for the tools it can call.

For example, instead of letting the agent decide how to query a database, define a tool:

```json
{
  "name": "query_database",
  "description": "Query the customer database for specific records",
  "parameters": {
    "type": "object",
    "properties": {
      "table": { "type": "string", "enum": ["customers", "orders", "invoices"] },
      "filter_column": { "type": "string" },
      "filter_value": { "type": "string" }
    },
    "required": ["table", "filter_column", "filter_value"]
  }
}
```

By enforcing this schema, you reduce hallucination. The LLM doesn’t invent column names; it selects from the defined options.

### Step 3: Add Validation and Self-Correction

No LLM output is perfect on the first try. A robust workflow includes a validation step.

After the executor returns a result, run a validation function. If the result is invalid (e.g., the API returned an error, or the data format is wrong), feed the error back into the LLM with a specific instruction:

> "The previous action failed because [error message]. Please retry with corrected parameters."

Limit the number of retries (e.g., 3 attempts) to prevent infinite loops. If it fails three times, transition to an `Error` state and notify the user.

### Step 4: Manage Context Window Efficiently

Agent workflows can generate long conversation histories. If you don’t manage context, you’ll hit token limits quickly and lose important earlier instructions.

I use a sliding window approach:
*   Keep the system prompt and recent interactions in memory.
*   Summarize older interactions and store the summary in a vector database or long-term memory.
*   Only load relevant summaries when needed.

This keeps the context window lean and focused on the current task.

## 3. A Concrete Example: Invoice Processing Agent

Let’s build a simple invoice processing workflow.

**Goal:** Extract data from an uploaded PDF invoice, validate it against the company’s database, and approve it if it matches.

**Workflow Steps:**

1.  **Input:** User uploads a PDF.
2.  **Extraction Tool:** Use an OCR tool (like Tesseract or a cloud API) to extract text. *Not the LLM.* LLMs are slow and expensive for raw text extraction.
3.  **Parsing Tool:** Send the extracted text to the LLM with a strict schema to extract: `vendor_name`, `amount`, `date`, `invoice_id`.
4.  **Validation Tool:** Query the database for `invoice_id`.
    *   If found, compare `amount` and `date`.
    *   If mismatch, flag for human review.
    *   If match, mark as `approved`.
5.  **Output:** Return the status to the user.

**Why this works:** The LLM only handles the unstructured part (text parsing). The structured part (database validation) is handled by deterministic code. This hybrid approach is far more reliable than using an LLM for everything.

## 4. The Honest Trade-Off: Latency vs. Accuracy

The main drawback of this structured approach is latency. Each step—tool call, validation, potential retry—adds time. A simple chatbot response might take 2 seconds. A complex agent workflow with 5 tool calls and validation might take 10–15 seconds.

To mitigate this:
*   Use asynchronous execution where possible.
*   Stream partial results to the user (e.g., "Extracting text... Validating...").
*   Cache frequent queries.

You trade speed for reliability. In business workflows, reliability is usually worth the wait.

## 5. Testing Your Workflow

Don’t deploy an agent workflow without testing. Create a suite of test cases:

*   **Happy Path:** Valid input, correct output.
*   **Edge Cases:** Missing fields, invalid dates, duplicate invoices.
*   **Failure Modes:** API downtime, network errors, LLM hallucination.

Use a framework like `pytest` to automate these tests. Mock the external tools so you can test the logic without hitting live APIs.

## Conclusion

Building AI agent workflows is less about prompting and more about engineering. By separating planning, execution, and validation, and by using strict schemas for tool use, you create systems that are predictable and maintainable. Start simple, test thoroughly, and always have a fallback for when the LLM makes a mistake. The goal isn’t to replace human judgment, but to augment it with reliable, automated workflows.
