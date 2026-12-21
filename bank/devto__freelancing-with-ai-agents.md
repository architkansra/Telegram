# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice delivering code, copy, and data analysis for clients worldwide. By integrating an AI agent into my workflow I can automate repetitive tasks, scale my output, and focus on higher‑value creative decisions.

## The Core Setup

I use Python to call the OpenAI GPT‑4 API via the official `openai` client. The agent runs inside a lightweight Docker container, which keeps the environment consistent across client machines. My prompt engineering pipeline follows three steps:

1. **Task Definition** – I write a concise brief in a Notion database, tagging the request with a project ID and desired deliverable type.
2. **Agent Execution** – The Notion entry triggers a Zapier webhook that starts the Docker container. Inside, a LangChain agent reads the brief, calls the GPT‑4 API, and returns the result in JSON format.
3. **Review & Delivery** – The JSON is parsed by a small script that populates a Google Sheet. I open the sheet, verify the output, and then use Stripe to generate an invoice automatically.

## Concrete Numbers

- I charge $55 per hour for my services.
- My average project size is $2,500, which translates to roughly 45 billable hours.
- The AI agent processes about 300 API calls each week, costing me roughly $10 in compute fees.
- I handle roughly 12 projects per month, which means the agent saves me an estimated 8 hours of manual data entry and research per week.
- My client satisfaction score, measured via a post‑project survey, averages 4.8 out of 5.

## Tools I Rely On

- **Python 3.11** with `openai`, `langchain`, and `requests` libraries.
- **Docker** for containerizing the agent.
- **Notion** for task tracking and client communication.
- **Zapier** to glue Notion, Docker, and Google Sheets together.
- **Google Sheets** for transparent time logging.
- **Stripe** for automated invoicing and payment tracking.
- **GitHub Actions** for continuous testing of the agent’s output against a suite of unit tests.

## Workflow Steps in Detail

1. **Create a client brief** in Notion, attaching any reference files.
2. **Trigger the Zapier webhook**; the agent container spins up and fetches the brief.
3. **Agent reads the brief**, constructs a prompt that includes the required format, and sends it to GPT‑4.
4. **GPT‑4 returns structured data** (e.g., JSON) that matches a predefined schema.
5. **Python script validates the schema** and writes the result to the Google Sheet.
6. **I review the sheet**, make minor adjustments if needed, and click a button that calls Stripe to send the invoice.
7. **Client pays**, and the Google Sheet automatically marks the project as “Completed”.

## One Honest Limitation

The main trade‑off I face is the need to spend time refining prompts. While the agent dramatically reduces manual research, an ambiguous brief can cause the model to produce off‑target output, leading to extra revision cycles that eat into billable hours. I mitigate this by adding explicit formatting instructions to every brief, but that extra upfront effort is a constant balancing act.

By keeping the system modular and focusing on clear, repeatable prompts, I can freelance with AI agents without sacrificing quality or consistency, even as the industry evolves.
