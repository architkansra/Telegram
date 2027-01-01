# Freelancing with AI agents

# Freelancing with AI Agents

I have built a sustainable freelance practice by delegating repetitive development tasks to AI agents. The work flows from client brief to delivery without the need for me to write every line of code myself.

## Choosing the Right Niche  

I focus on high‑volume, well‑defined tasks such as generating boilerplate code, converting markdown to HTML, or creating data‑validation scripts. By narrowing the scope, the agent can operate reliably and I can price the work competitively.

## Building a Prompt Library  

I maintain a collection of reusable prompts stored in a GitHub repository. Each prompt includes:
- Input format description (e.g., “Given a list of JSON objects, output a TypeScript interface”).
- Desired output format (e.g., “Return only the code block, no explanations”).
- Constraints such as token limits (I cap context at 2000 tokens) and style guides (PEP8 for Python, Google Java style for Java).

I version each prompt with a numeric identifier (e.g., `prompt-001`) so I can reference it in my workflow scripts.

## Automating Workflows with LangChain  

I use LangChain to chain together LLM calls, external APIs, and file system operations. A typical pipeline looks like this:
1. **Parse** the client request into a structured JSON payload.
2. **Select** the appropriate prompt from the library based on the task type.
3. **Invoke** the LLM via the OpenAI API, passing the prompt and the client data.
4. **Post‑process** the response with a Python script that validates syntax, runs unit tests, and formats the output.
5. **Package** the final files into a zip archive and upload to the client’s repository via a GitHub Actions workflow.

This pipeline reduces manual effort from an estimated 12 hours per project to roughly 4 hours, allowing me to take on three additional clients each month.

## Pricing and Client Management  

I charge a flat rate of $45 per hour for AI‑augmented work, which translates to $180 for a typical 4‑hour project. I track time in Toggl and invoice through FreshBooks automatically using a Zapier integration that triggers when a GitHub issue is closed.

## Quality Control and the Trade‑off  

The main limitation I face is the occasional hallucination of the LLM, which can produce syntactically correct but logically incorrect code. To mitigate this, I run an automated linting step with ESLint for JavaScript and PyLint for Python, and I review the output before delivery. This extra verification adds about 30 minutes of overhead per project, representing a trade‑off between speed and reliability.
