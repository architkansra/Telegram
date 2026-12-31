# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I’ve been freelancing for several years, and incorporating AI agents has reshaped how I deliver client work. Below is the exact workflow I use, the tools involved, the measurable impact, and the single limitation I’ve encountered.

## The Core Workflow

1. **Define the client brief in a Notion page**  
   I copy the brief into a Notion database entry, tagging it with the project type (e.g., “blog post”, “landing page”, “data analysis”). This provides a consistent structure for the agent.

2. **Create a LangChain pipeline**  
   - **Agent**: I use a LangChain `OpenAIChatAgent` with the GPT‑4 model.  
   - **Memory**: A simple `ConversationBufferMemory` stores the last two exchanges, keeping the context focused.  
   - **Tools**: I attach a `search` tool that queries the web via the SerpAPI, and a `calculator` tool for quick math.  

3. **Prompt design**  
   My prompt instructs the agent to:  
   - Summarize the brief in one sentence.  
   - List required research topics.  
   - Generate a step‑by‑step outline.  
   - Produce a first draft in Markdown.  

4. **Execution**  
   I run the pipeline with a single command:  
   ```bash
   python run_agent.py --brief "client‑brief‑id"
   ```  
   The agent fetches relevant web pages, calculates word counts, and outputs a ready‑to‑edit Markdown file.

5. **Review & polish**  
   I open the Markdown in VS Code, run a linter, and make targeted edits. Typically, the draft is 80 % complete, saving me roughly 3.5 hours of research and outline work per project.

## Tools & Numbers

| Tool | Purpose | Approx. Cost per Project |
|------|---------|--------------------------|
| OpenAI GPT‑4 (API) | Text generation & reasoning | $0.01 (≈500 tokens) |
| SerpAPI | Web search | $0.05 per 1000 requests |
| LangChain (local) | Orchestration | $0 (open source) |
| Notion | Brief storage | $0 (personal plan) |
| VS Code | Editing | $0 (free) |

A typical blog post (1500 words) costs about $0.01 in API fees and 5 minutes of my time to review, compared with an estimated 4 hours of manual research and drafting. At my rate of $50 per hour, that’s a $175 saving per piece.

## Concrete Steps I Follow

1. **Set up the environment**  
   ```bash
   pip install langchain openai python-dotenv
   export OPENAI_API_KEY=your_key
   ```

2. **Write the prompt** (saved as `prompt.txt`)  
   ```
   You are a research assistant. Given the following client brief, produce:
   1. One‑sentence summary.
   2. List of three research topics.
   3. Outline with headings.
   4. First draft in Markdown, using placeholders for data.
   ```

3. **Run the agent**  
   ```bash
   python -c "
   from langchain.llms import OpenAI
   from langchain.agents import load_tools, initialize_agent, AgentType
   from langchain.memory import ConversationBufferMemory
   import os

   llm = OpenAI(temperature=0.2, model='gpt-4')
   memory = ConversationBufferMemory(memory_key='chat_history')
   tools = load_tools(['search', 'calculator'], llm=llm, memory=memory)
   agent = initialize_agent([tools], llm, agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION, memory=memory)
   response = agent.run(open('prompt.txt').read())
   print(response)
   "
   ```

4. **Iterate**  
   If the output misses a key point, I add a short follow‑up prompt: “Include a paragraph on SEO best practices.” The agent revises in under a minute.

## The Trade‑Off

The most noticeable limitation is the need for careful prompt engineering. When a client’s brief contains ambiguous language — e.g., “modern design” without specifying color palette or typography — the agent may generate a generic outline that requires manual correction. On average, this adds about 15 minutes of oversight per project, which offsets part of the time saved.

## Why It Works for Me

- **Consistency**: The same pipeline produces a comparable structure for every brief, reducing back‑and‑forth with clients.  
- **Scalability**: I can handle multiple clients simultaneously because the agent runs independently of my hourly availability.  
- **Cost
