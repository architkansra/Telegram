# AI agents

# AI Agents for Sustainable Online Earnings

I have built a system of autonomous AI agents that generate revenue through a variety of online channels. The setup runs on a modest cloud VM, uses Python 3.11, and leverages the OpenAI API for language tasks, LangChain for orchestration, and a PostgreSQL database to store task queues.

**Step 1 – Define the revenue goal**  
I set a concrete target: $500 per month from three distinct streams – micro‑task completion, content generation for niche blogs, and automated customer support replies. Each stream is assigned its own agent.

**Step 2 – Choose the toolset**  
- Language model: OpenAI GPT‑4 (paid per token)  
- Orchestration framework: LangChain with a custom Python wrapper  
- Database: PostgreSQL 15, managed on a digital‑ocean droplet  
- Scheduler: A simple cron‑style script that triggers agents every hour

**Step 3 – Build the agents**  
Each agent follows a three‑stage pipeline:

1. **Task intake** – The scheduler pushes a JSON payload (e.g., “write a 500‑word blog post on sustainable gardening”) into a PostgreSQL table.  
2. **Processing** – The agent pulls the payload, calls the language model via the OpenAI API, and receives a response in under 3 seconds on average.  
3. **Delivery** – The final text is posted to a WordPress site using the REST API, or sent to a micro‑task platform via their webhook.

I run five agents in parallel, each dedicated to a specific niche (e.g., “vegan recipes”, “remote work tools”). The total monthly token consumption is approximately 1.2 million tokens, costing about $24 in API fees.

**Step 4 – Monitor and iterate**  
I track three metrics in a Grafana dashboard:  
- Tokens used per agent (average 240 k)  
- Success rate of task completion (currently 96 %)  
- Net profit after API and hosting costs (averaging $515)

**Limitation**  
The main trade‑off is latency versus cost: speeding up the pipeline by reducing the number of API calls lowers revenue per hour, while minimizing latency increases token usage and pushes the system toward the $24 monthly API ceiling. Balancing these factors requires constant tweaking of prompt length and batching strategy.
