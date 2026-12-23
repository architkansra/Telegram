# Freelancing with AI agents

# Freelancing with AI Agents

I have built a sustainable freelance practice by pairing my expertise with AI agents that handle repetitive coding, documentation, and testing tasks. Below is the workflow I follow, the tools I use, and the concrete numbers that keep my business running smoothly.

## Setting Up the Agent Environment  

I create a Docker container that runs Python 3.11, with 2 CPU cores and 8 GB of RAM. Inside the container I install the following packages:  

- `langchain` (latest version)  
- `openai` (v1.54)  
- `requests` (v2.31)  

I store the container image in GitHub Packages so I can spin up a fresh environment for each new client without manual setup.  

## Defining the Scope  

Before I start, I write a short brief in Notion that lists the deliverables, the expected line count, and the deadline expressed in effort units (e.g., “150 lines of code, 5 hours of polishing”). I then break the work into three phases:  

1. **Prompt Design** – I spend roughly 5 hours crafting prompts that specify the programming language, the algorithmic approach, and the style guide.  
2. **Agent Execution** – The AI agent writes the initial code, runs unit tests, and generates documentation. I monitor its output via a GitHub Actions workflow that logs each run.  
3. **Human Review** – I allocate 3 hours to review, refactor, and verify that the solution meets the client’s quality standards.  

## Pricing and Billing  

I charge a flat rate of $35 per hour of human effort. For a typical 150‑line project, the total effort is about 8 hours (5 hours design + 3 hours review), which translates to $280. I invoice through Stripe and set payment terms of “due on receipt” to keep cash flow simple.  

## Tools for Delivery  

- **Version Control**: All code lives in a private GitHub repository; the client receives read‑only access.  
- **Documentation**: I use MkDocs to generate static site documentation from the agent‑produced markdown files.  
- **Communication**: Weekly updates are sent via email; I attach a PDF summary exported from Notion.  

## Limitations and Trade‑Offs  

The primary trade‑off is the balance between speed and depth of domain knowledge. AI agents can generate clean, functional code quickly, but they may miss subtle business rules or industry‑specific conventions that only a seasoned practitioner knows. To mitigate this, I always perform a thorough review and, when needed, manually adjust the output to align with the client’s exact requirements. This extra review step adds time, but it preserves the quality that my clients expect.

By keeping the technical stack consistent, charging transparent hourly rates, and allocating dedicated time for human oversight, I can offer reliable freelance services that leverage AI agents without sacrificing the personal touch that defines my work.
