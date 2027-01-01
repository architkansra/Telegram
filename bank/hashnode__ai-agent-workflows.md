# AI agent workflows

## Building Reliable AI Agent Workflows

I design AI agent workflows that transform a single prompt into a sequence of autonomous steps. My current stack includes Python 3.11, LangChain, OpenAI’s gpt-4o-mini, PostgreSQL, and Docker for container isolation.

### Core Components and Quantities
- **Python version:** 3.11  
- **LLM:** gpt-4o-mini, temperature 0.2, max tokens 300 per call  
- **Container resources:** 2 CPU cores, 4 GB RAM per container  
- **Compute node:** 8 vCPU, 16 GB RAM (host machine)  
- **Database rows:** each contains a UUID, input text, output text, and a numeric ID  

### Step‑by‑Step Workflow

1. **Define the objective**  
   I write a one‑sentence description of the task, e.g., “Summarize the key points from a technical article and output a JSON list of items.”

2. **Create a prompt template**  
   The template includes the task description, a brief context block, and explicit formatting instructions. I keep the template under 150 tokens to stay within the LLM’s context window.

3. **Instantiate the planner agent**  
   I define a `Planner` class that receives the prompt, calls the LLM, and returns a structured outline (list of steps). I limit the planner’s output to 200 tokens to avoid runaway generation.

4. **Instantiate the executor agent**  
   The `Executor` class takes the outline, iterates over each step, invokes the LLM for the sub‑task, and collects results. I allocate 1 CPU core and 2 GB RAM to each executor container to isolate work.

5. **Instantiate the reviewer agent**  
   The `Reviewer` class validates the final JSON against a schema (e.g., required keys, data types). If validation fails, it returns a “retry” flag; otherwise it returns “approved”.

6. **Router logic**  
   A simple router inspects the planner’s output format. If the output is a list of steps, it routes to the executor; if the output is already JSON, it skips directly to the reviewer.

7. **Persistence**  
   After each agent finishes, I write its input and output to a PostgreSQL table using a UUID as the primary key. This ensures that the full history is recoverable without relying on any external timestamp.

### Tools and Configurations
- **LangChain:** chains the three agents with minimal overhead.  
- **Docker:** runs each agent in its own container; I set the memory limit to 5 GB to prevent runaway processes.  
- **PostgreSQL:** stores results; I use the `jsonb` data type for the output column to preserve structure.  
- **Monitoring:** I log each agent’s token usage and response time to a separate metric store; average latency per step is ~180 ms.

### Honest Limitation / Trade‑off
The main trade‑off is latency versus flexibility. Adding an extra reviewer agent improves correctness but increases total runtime by roughly 200 ms per execution. Reducing the number of agents speeds things up, yet the system becomes more brittle when faced with unexpected input formats. I accept this compromise because reliability outweighs raw speed for my use case.
