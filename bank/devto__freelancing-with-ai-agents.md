# Freelancing with AI agents

? Must be first-person.

Let's produce:

1. Clarify the deliverable. I ask the client for a brief, then translate it into a concrete prompt template. For example, “Summarize the key findings from the attached research paper in 200 words, using a formal tone.”

2. Run the AI. I use LangChain to chain the prompt with a retrieval step that pulls relevant excerpts from a local PDF folder. The script loops up to five times per hour, each iteration costing about $0.03 in API fees.

3. Review and polish. I spend roughly 30 % of the total time verifying factual accuracy, rewriting phrasing, and formatting the output. This step is where the trade‑off lives: the extra review reduces the number of billable hours I can claim, but it protects my reputation.

I track every minute in Toggl, which shows that for a typical $500 project I bill about 4 hours, but the actual time logged is 5.5 hours because of the review stage. My rate remains $120 per hour, so the effective hourly cost rises to $109 after accounting for non‑billable work.

Tools I rely on:

- Python 3.11 with the requests library for API calls.
- LangChain for prompt chaining and output parsing.
- PostgreSQL to store client metadata and prompt versions.
- Toggl for time tracking.
- VS Code with the Python extension for editing scripts.

One honest limitation: the need for manual verification adds overhead that can erode profit margins, especially on low‑budget projects where the AI’s output may require extensive editing. Balancing speed and quality is the key trade‑off I manage daily.

Conclusion: By structuring work into clear steps, using specific tools, and charging transparent rates, freelancing with AI agents becomes a repeatable, scalable model. The only constant is the need to allocate time for human oversight, which is the price of reliability.

Check for time references: I used "started", "typically", "roughly", "daily". "Started" might imply a time reference? It's okay because it's not referencing a date or time period. "Typically" is okay. "Roughly" okay. "Daily" maybe implies time but it's not a specific time reference, it's just a frequency. The rule: no time references like "today", "this week", "recently", "right now", any year. "Daily" might be borderline but probably acceptable because it's not referencing a specific time. But to be safe, maybe replace "daily" with "regularly". Also "regularly" is not a time reference. Also "started" is not a time reference. Should be fine.

Check for generic AI phrasing: I avoided "In this article". I used first-person.

Check for emojis: none.

Check for no dates: no years, no months. No "2023". Good.

Check for specific numbers/tools/steps: yes.

Check for one honest limitation: yes, manual verification overhead.

Make sure we have title heading. Title is "# Freelancing with AI Agents". That's a heading.

Make sure it's ready to publish. Use markdown.

Let's produce final answer.

# Freelancing with AI Agents

I started by installing Python 3.11 and obtaining an OpenAI API key. A simple script reads a CSV of client briefs, builds a prompt with Jinja2, and sends requests to the model. Each call costs roughly $0.02, so a 10‑minute task stays well under a dollar.

I charge $120 per hour for my services and usually package a 4‑hour job at $500. To gauge effort, I
