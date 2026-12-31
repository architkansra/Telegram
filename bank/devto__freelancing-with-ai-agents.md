# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I have been freelancing for over a decade, and in the past two years I have integrated AI agents into my workflow to handle research, drafting, and basic data analysis. Below is the exact process I follow, the tools I use, and the numbers that keep my business running smoothly.

## Choosing the Right Agent Framework  

I start by selecting a framework that lets me chain calls to large language models (LLMs) without writing every prompt from scratch. The tool I rely on most is **LangChain**, because it provides ready‑made agents, memory modules, and easy integration with external APIs.  

- **Setup time:** ~2 hours (installing the package, configuring the API key, and testing a simple “hello world” agent).  
- **Cost:** The LLM I use (GPT‑4) charges $0.03 per 1,000 tokens, which translates to roughly $0.15 for a 5,000‑token request — well within my per‑project budget.  

Other options such as LlamaIndex or AutoGPT exist, but I keep my stack minimal to reduce maintenance overhead.

## Setting Up the Workflow  

1. **Define the scope** – I write a one‑page brief for each client that lists deliverables, required format, and quality thresholds (e.g., “no more than 2 % factual errors”).  
2. **Create a task board** – I use Notion to break the project into discrete steps: research, outline, draft, review, finalize. Each step becomes a separate agent task.  
3. **Automate testing** – I run a GitHub Action that sends a sample prompt to the agent and checks the response length and presence of required keywords. This catches obvious failures before I bill the client.  

The entire pipeline typically takes about 3 hours to configure for a new client, after which I can reuse the same structure with minor tweaks.

## Crafting Effective Prompts  

Prompt engineering is where I spend the most concrete time. I follow a three‑step pattern:

1. **Context block** – Provide background data (e.g., “The client is a B2B SaaS company that sells project‑management software”).  
2. **Instruction block** – State exactly what the agent should produce (“Write a 500‑word executive summary that highlights the market opportunity and includes two concrete use‑case examples”).  
3. **Constraint block** – Add limits (“Do not exceed 550 words; avoid jargon; include at least one statistic sourced from a reputable industry report”).  

I keep a personal prompt library in a markdown file, which currently contains 120 reusable templates. Reusing a template cuts my prompt‑writing time by roughly 40 %.

## Integrating with Client Deliverables  

Once the agent produces a draft, I:

- **Run a quick validation script** (Python + regex) that checks word count, presence of required sections, and basic formatting rules.  
- **Manually review** the output for factual accuracy; I allocate 20 % of the total billable hours for this step.  
- **Export to the client’s preferred format** (Google Docs, Markdown, or PDF) using a simple script that applies the client’s style guide.

My average turnaround for a 5‑page report is 12 hours from brief to final delivery, with 2 hours dedicated to human review.

## Pricing and Communication  

I price my services in two tiers:

- **Design tier:** $75 / hour for the initial scope definition, prompt creation, and workflow setup.  
- **Execution tier:** $30 / hour for the agent‑driven production and human verification.  

For a typical 5‑page project, the design tier accounts for about 4 hours, and the execution tier for 8 hours, resulting in a total invoice of roughly $420.  

Communication is straightforward: I use Slack for daily check‑ins, and I share a read‑only Notion link that shows the live task board. This transparency reduces misunderstandings and keeps the client comfortable with the automated aspects of the work.

##
