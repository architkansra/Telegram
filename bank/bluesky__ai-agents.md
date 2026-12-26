# AI agents

## Deploying an AI Agent for Automated Online Income

I started by selecting a lightweight language model that fits my budget, then I wired it into a Python script using the LangChain library. The agent receives a prompt, decides which tool to call, and returns the result to the user.

**Step 1 – Choose the model**  
I opted for a 7‑billion‑parameter model hosted on a modest GPU instance (NVIDIA RTX 3060). The model costs roughly $0.45 per 1,000 tokens, which keeps the per‑run expense low.

**Step 2 – Set up the toolchain**  
I installed LangChain, connected the model via the OpenAI API, and added a vector store using Chroma. The vector store holds short excerpts of past earnings reports, allowing the agent to retrieve relevant context without re‑reading the whole file.

**Step 3 – Define the workflow**  
The script follows these steps:  
1. Load the latest CSV of transaction logs (about 12 KB).  
2. Prompt the agent with “Summarize the net profit for the past month and suggest one improvement.”  
3. The agent decides to use the “search” tool (Chroma query) to locate entries mentioning “profit” and then calls the “calculator” tool to compute totals.  
4. It formats the answer as plain text and writes it to a log file.

**Step 4 – Automate execution**  
I configured a cron job on a Linux server to run the script every hour. The job restarts the Python process if it crashes, ensuring continuous operation.

**Step 5 – Monitor and iterate**  
I set up a simple dashboard using Grafana to track token usage and error rates. When token consumption spikes above 80 % of the budget, I manually throttle the prompt length by 20 % to stay within limits.

**Limitations**  
The main trade‑off I’ve observed is the need for periodic retraining of the model to keep up with new financial terminology. Doing so costs additional compute time and can temporarily reduce the agent’s responsiveness. I mitigate this by scheduling retraining during off‑peak hours.
