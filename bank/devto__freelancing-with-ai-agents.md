# Freelancing with AI agents

# Freelancing with AI Agents

I started freelancing with AI agents three years ago, after I realized that repetitive coding tasks could be automated with the right prompts. My first client was a small e‑commerce shop that needed a product‑description generator. I built a custom GPT‑4 agent that could take a CSV of product specs and output SEO‑friendly copy in under a minute. The client paid $1,200 for the initial setup and then $250 per batch of 100 descriptions. That early win taught me how to structure a reliable AI‑driven service.

## Choosing the Right Agent

I experimented with several platforms before settling on a stack that balances flexibility and cost:

- **Prompt engineering:** I use a local Notion database to store prompt templates, version‑controlled with Git. Each template is a markdown file with placeholders like `{{product_name}}` and `{{key_features}}`.
- **Execution engine:** For Python‑based agents, I run the code on a cheap AWS Lambda function (≈ $0.20 per million invocations). For text‑only tasks, I prefer the OpenAI API with a $0.02 per 1,000 tokens cost structure.
- **Monitoring:** I log each request and response in a Google Sheet via Zapier, which triggers a daily summary email. This simple audit trail helped me spot a 15 % drop in quality when the temperature parameter was set too high.

## Step‑by‑Step Workflow

1. **Discovery call** – I ask the client to list the exact output format, word count, and any brand tone guidelines. I record these details in a Notion page titled “Project Blueprint.”
2. **Prompt creation** – I draft a prompt that includes system instructions, few‑shot examples, and the client‑specific variables. I test it with a handful of sample inputs and iterate until the output meets a 90 % accuracy threshold in my internal checklist.
3. **Prototype run** – I run a small batch (10–20 items) using the chosen API or Lambda. I review the results in a Jupyter notebook, noting any deviations.
4. **Automation setup** – If the prototype is solid, I wrap the logic in a Zapier workflow that triggers on a new row in Google Sheets. The workflow calls the API, stores the result back in the sheet, and notifies the client via email.
5. **Delivery** – I export the final CSV or JSON file, zip it, and send it through a secure link (e.g., Dropbox Shared Folder). I also include a short README that explains how to adjust the variables for future runs.

## Pricing Model

I charge a base fee for the initial prompt development (usually $800–$1,500) and a per‑batch rate that covers execution and quality assurance (typically $200–$400 per 100 items). This structure lets clients see a clear cost breakdown and avoids surprise hourly charges.

## Tools I Rely On

- **Notion** – for project docs and prompt versioning.
- **GitHub** – to manage prompt files and keep a changelog.
- **Zapier** – for low‑code automation between spreadsheets and APIs.
- **Google Sheets** – as a simple database that both I and the client can edit.
- **AWS Lambda** – for scalable, pay‑per‑use execution of custom code.

## One Honest Limitation

The biggest trade‑off I’ve encountered is the **inability to capture nuanced client intent**. AI agents excel at pattern‑based tasks, but they struggle with ambiguous briefs that require empathy or creative judgment. In those cases, I must spend extra time clarifying requirements or supplement the agent with a human review, which eats into my margin. I’ve learned to flag any project with a “high ambiguity” score in my Notion template, ensuring I allocate sufficient time upfront.

## Scaling the Business

To scale, I outsource the prompt‑testing phase to a junior associate who validates outputs against the checklist. This frees me to focus on higher‑value client acquisition, such as LinkedIn outreach and niche forums where I share case studies (e.g., “Reduced copy‑generation time by 70 % for a SaaS startup”). By keeping the core workflow tight and the client communication clear, I can handle 5–7 concurrent projects without a drop in quality.

Freelancing with AI agents isn’t a magic bullet, but it turns repetitive work into a repeatable service. The right combination of prompt design, low‑cost compute, and disciplined documentation lets you deliver consistent value while maintaining healthy margins. The key is to stay honest about the limits of the technology and to build processes that compensate for them.
