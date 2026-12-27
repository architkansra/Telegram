# Freelancing with AI agents

## Freelancing with AI Agents

I have built a freelance practice around AI agents, treating each project as a repeatable workflow that can be delivered without seasonal fluctuations. My clients range from startups needing data pipelines to agencies requiring content generation, and I handle them all with the same toolset.

**Tool stack**  
- Python 3.11, virtual environments, and Poetry for dependency management.  
- OpenAI API (gpt‑4o) for language understanding and generation.  
- LangChain for chaining prompts, memory, and external tools.  
- Pandas and NumPy for data manipulation; Plotly for quick visualizations.  
- GitHub for version control, with a private repo per client.  
- AWS Lambda (Node.js runtime) for lightweight task execution, invoked via API Gateway.  
- Stripe for invoicing; I bill $50 per hour of human oversight and $0.15 per processed token.  
- Notion for project tracking; I allocate 20 % of each project budget to prompt refinement and testing.

**Workflow steps**  
1. **Discovery call** – I ask the client to describe the desired outcome in plain language, then I capture the requirements in a Notion page.  
2. **Scope definition** – I break the work into discrete tasks, assign an estimated token count, and set a maximum runtime per Lambda function (e.g., 300 seconds).  
3. **Agent design** – I create a LangChain agent that uses the OpenAI model for reasoning, a Pandas tool for data handling, and a custom “file‑writer” tool for output storage.  
4. **Prompt engineering** – I spend about three hours per week refining prompts, testing variations, and logging success rates. In my experience, a well‑crafted prompt reduces manual correction to under 10 % of the output.  
5. **Development** – I write the code, commit to GitHub, and set up a GitHub Action that runs unit tests against a synthetic dataset before deployment.  
6. **Client testing** – I share a temporary endpoint; the client runs a short scenario and reports any gaps. I iterate on the agent within the same repo, keeping the history clean for future reuse.  
7. **Delivery** – Once the agent passes the client’s checklist, I package the final artifacts (CSV files, PDF reports, or API endpoints) and send a Stripe invoice. Payment is due within 14 days of delivery.

**Pricing model**  
I charge a flat hourly rate for any human‑in‑the‑loop work, and a per‑token fee for fully automated execution. For a typical data‑cleaning project that consumes 1 million tokens, the automated portion costs $150, while two hours of oversight add $100, bringing the total to $250. This transparent breakdown helps clients see where their money goes.

**Limitation and trade‑off**  
The main limitation is that ambiguous client briefs can cause the agent to misinterpret requirements, leading to extra manual rework. To mitigate this, I allocate extra time for clarification, which reduces billable hours but ensures higher client satisfaction. The trade‑off is between speed of delivery and the need for thorough upfront clarification.

Freelancing with AI agents lets me deliver consistent, high‑quality results while scaling my capacity without hiring additional staff. By keeping the technical stack simple, pricing transparent, and acknowledging the need for clear client communication, I maintain a sustainable practice that works whether the article is read tomorrow or months from now.
