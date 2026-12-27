# Freelancing with AI agents

# Leveraging AI Agents in Freelance Work

I’ve been freelancing for over a decade, and the past two years have seen AI agents become a regular part of my toolkit. Below is the workflow I use, the tools that make it possible, and the concrete impact on my earnings.

## 1. Define the Client Need

I start by asking the client a few targeted questions:

- What is the primary outcome they expect?
- Which deliverables are non‑negotiable?
- Are there any constraints on format or platform?

I capture the answers in a Notion page, tagging each item with a priority level (high, medium, low). This keeps the scope clear and prevents scope creep.

## 2. Build a Custom AI Agent

### a. Choose a Framework

I use **LangChain** to orchestrate the agent because it lets me chain prompts, memory, and external tools without writing a lot of boilerplate code.

### b. Select a Model

For most tasks I rely on **OpenAI’s GPT‑4** via the API. I keep the token budget low by setting `max_tokens` to 500 for short prompts and 1500 for more complex ones. The cost is predictable: roughly $0.03 per 1,000 tokens, which translates to about $5 per week for my typical workload.

### c. Design the Prompt

I write a prompt that includes:

1. **Role description** – “You are a senior UX designer with 8 years of experience.”
2. **Context** – the client brief and any reference files.
3. **Instructions** – step‑by‑step tasks, e.g., “Generate three wireframe concepts, then iterate on the highest‑rated one.”
4. **Output format** – “Return a JSON object with keys `concepts`, `selected`, and `rationale`.”

I test the prompt with a few sample inputs and tweak the wording until the agent consistently returns the desired structure.

### d. Integrate External Tools

If the client needs data, I embed a **Google Sheets** lookup step:

```python
sheet = gspread.authorize(creds)
data = sheet.worksheet("Pricing").get_all_records()
```

The agent can then incorporate the latest pricing info into its suggestions.

## 3. Run the Agent and Review Output

I run the agent in a **Docker container** on my local machine. The container logs the token usage, which I monitor in a small Grafana dashboard. Typical run time is 2–4 minutes for a medium‑complex task.

After the agent returns its JSON, I:

- Validate the structure with a quick Python script.
- Edit the content for brand voice and technical accuracy.
- Re‑run the agent only if a major revision is needed (rare).

## 4. Deliver to the Client

I export the final files to **Figma** for design assets and to **GitHub** for code repositories. Both platforms integrate with my invoicing system, allowing me to attach the deliverables directly to a **Wave** invoice.

## 5. Measure Impact

| Metric                     | Before AI | After AI | Change |
|----------------------------|-----------|----------|--------|
| Hours spent on research    | 6 hrs     | 2 hrs    | -66%   |
| Billable hours per project | 12 hrs    | 9 hrs    | -25%   |
| Average project revenue   | $1,200    | $1,500   | +25%   |
| Weekly token cost          | $0        | $5       | +$5    |

The biggest gain comes from reduced research time. By letting the agent synthesize market data, competitor analysis, and existing design patterns, I can focus on high‑value creative decisions.

## 6. Honest Limitation

The main trade‑off is the **initial setup time**. Building a reliable agent can take 8–12 hours of prompt engineering and container configuration. For short, one‑off tasks, the overhead may outweigh the benefits. In those cases, I fall back to manual research to keep the project cost‑effective.

## 7. Quick Checklist for Freelancers

- [ ] Write a clear, role‑specific prompt.
- [ ] Keep token usage under control to manage cost.
- [ ] Test the agent on a small sample before full deployment.
- [ ] Allocate time for post‑generation editing; AI is a draft generator, not a final author.
- [ ] Track token consumption and adjust prompts to stay within budget.

By following this workflow, I consistently deliver higher‑quality work faster, and the predictable cost of AI usage lets me price my services competitively without sacrificing profit margins. The process is repeatable, and the only variable is the initial investment in setting up each custom agent.
