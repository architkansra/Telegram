# AI agents

# Building Practical AI Agents: A Hands‑On Guide  

---  

## Why I Turned to AI Agents  

A few months after my first experiment with a simple chatbot, I realized the real power of an *agent*—a system that can **decide**, **act**, and **learn** in a loop. The difference is subtle but profound: a chatbot answers a question; an agent **pursues a goal**, pulls in external tools, and adapts its plan as new information arrives.  

I wanted an agent that could:

1. **Research** a topic from the web.  
2. **Summarize** the findings in a concise report.  
3. **Schedule** a follow‑up task in my calendar.  

Below is the exact workflow I built, the tools I chose, and the trade‑offs I discovered along the way.  

---  

## Core Components of an AI Agent  

| Component | What It Does | Typical Tool |
|-----------|--------------|--------------|
| **LLM Core** | Generates reasoning, natural‑language output, and prompts for other modules. | OpenAI `gpt‑4o`, Anthropic `claude-3` |
| **Planner** | Breaks a high‑level goal into ordered sub‑tasks. | ReAct pattern, LangChain `AgentExecutor` |
| **Tool Wrappers** | Provides a programmatic interface to external services (web search, calendar API, file system). | `serpapi`, Google Calendar API, local `os` module |
| **Memory Store** | Persists short‑term context (the last N interactions) and optionally long‑term facts. | Pinecone vector DB, SQLite |
| **Execution Loop** | Repeats *think → act → observe* until the goal is satisfied or a max step count is reached. | Custom `while` loop in Python |

---  

## My Toolkit (All Open‑Source or Freely Accessible)

- **Python 3.11** – the runtime for all code.  
- **LangChain 0.1.x** – orchestrates LLM calls, tool integration, and memory.  
- **OpenAI SDK** – for LLM access (API key stored securely).  
- **SerpAPI** – reliable Google search results (free tier sufficient for low‑volume use).  
- **Google Calendar API** – creates events from the agent’s output.  
- **SQLite** – lightweight, file‑based storage for short‑term memory.  

---  

## Step‑by‑Step: Building the “Research‑Summarize‑Schedule” Agent  

### 1. Set Up the Environment  

```bash
# Create an isolated environment
python -m venv ai-agent-env
source ai-agent-env/bin/activate

# Install required packages
pip install langchain openai serpapi google-api-python-client sqlite3
```  

### 2. Define the Tool Wrappers  

```python
from langchain.tools import BaseTool
import requests, json, os

class WebSearchTool(BaseTool):
    name = "web_search"
    description = "Searches the web for a query and returns the top 3 snippets."

    def _run(self, query: str) -> str:
        resp = requests.get(
            "https://serpapi.com/search",
            params={"q": query, "api_key": os.getenv("SERPAPI_KEY")}
        )
        data = resp.json()
        snippets = [item["snippet"] for item in data["organic_results"][:3]]
        return "\n".join(snippets)

class CalendarTool(BaseTool):
    name = "add_event"
    description = "Adds a calendar event with title, date, and optional notes."

    def _run(self, title: str, date: str, notes: str = "") -> str:
        # Simplified example – real code needs OAuth flow
        return f"Event '{title}' scheduled for {date}. Notes: {notes}"
```  

### 3. Build the Planner (ReAct Style)  

```python
from langchain.agents import initialize_agent, AgentType

llm = OpenAI(model="gpt-4o", temperature=0)
tools = [WebSearchTool(), CalendarTool()]

agent = initialize_agent(
    tools,
    llm,
    agent=AgentType.REACT_ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)
```  

### 4. Add a Short‑Term Memory Store  

```python
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(k=5)  # keep last 5 steps
agent.memory = memory
```  

### 5. Execute the Goal  

```python
goal = """
Research the latest developments in quantum‑dot solar cells.
Summarize the findings in 200 words.
Create a calendar reminder titled "Review Quantum‑Dot Solar Report" for next Monday.
"""

result = agent.run(goal)
print(result)
```  

The agent will:

1. **Think**: “I need to search for quantum‑dot solar cells.”  
2. **Act**: Call `WebSearchTool`.  
3. **Observe**: Receive snippets, store them in memory.  
4. **Think**: “Now I must synthesize a concise summary.”  
5. **Act**: Generate the summary with the LLM.  
6. **Think**: “Finally I need to schedule a reminder.”  
7. **Act**: Call `CalendarTool`.  

The loop stops after the goal is marked *completed* or after 10 iterations (a safety ceiling).  

---  

## Real‑World Example (What I Got)  

```
--- Research Snippets ---
1. "Quantum‑dot solar cells have reached 18% conversion efficiency..."
2. "Recent perovskite‑QD hybrid devices show stability over 1000 hours..."
3. "Scalable roll‑to‑roll printing of QD layers reduces production cost..."

--- Summary (200 words) ---
Quantum‑dot solar cells are approaching commercial viability, with laboratory‑scale efficiencies climbing to 18% and stability improvements that extend operational lifetimes beyond 1,000 hours. The breakthrough stems from hybridizing quantum dots with perovskite matrices, which mitigates charge‑recombination losses while preserving the tunable bandgap of the dots. Recent roll‑to‑roll printing techniques enable large‑area fabrication at a fraction of traditional silicon‑cell costs, positioning QD technology as a compelling alternative for flexible and lightweight applications. Challenges remain in scaling up encapsulation methods to protect against moisture, but ongoing research points to graphene
