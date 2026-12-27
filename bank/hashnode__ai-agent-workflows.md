# AI agent workflows

# Building AI Agent Workflows That Actually Work: A Practitioner’s Guide

When I first started experimenting with AI agents, I treated them like magic boxes. You put a prompt in, and a perfect, structured output came out. It worked in isolation. But the moment I tried to chain these agents together to handle real-world tasks—like scraping a website, analyzing the data, and writing a report—the whole system collapsed. The hallucinations compounded. The context window overflowed. The costs skyrocketed.

I learned that building an AI agent workflow isn’t about writing the smartest prompt. It’s about designing a robust, fault-tolerant pipeline. Here is how I structure my workflows now, using tools like LangChain and custom Python scripts, and why I prioritize deterministic steps over pure creativity.

## 1. The Core Principle: Decompose, Don’t Delegate

The biggest mistake beginners make is asking a single LLM to "Do everything." An agent should not be a generalist; it should be a specialist in a narrow task. I break every complex workflow into three distinct phases: **Perception**, **Reasoning**, and **Action**.

*   **Perception:** Gathering data. This might mean reading a PDF, querying a database, or scraping a webpage.
*   **Reasoning:** Analyzing the data. This is where the LLM thinks, compares, and decides.
*   **Action:** Executing a task. This involves writing code, sending an email, or updating a CRM.

By separating these, I can swap out the LLM for the reasoning phase without breaking the data collection or the execution logic.

## 2. Tool Selection: Keeping It Simple

You don’t need a heavy framework like LangGraph for every project. For most workflows, I stick to a simple Python script with a few key libraries:

*   **LangChain:** For chaining prompts and managing context. It’s the industry standard for a reason—it handles the messy parts of token management and prompt formatting.
*   **Pydantic:** For structured output. LLMs are notorious for returning malformed JSON. Pydantic models force the LLM to return data in a specific schema, which makes parsing reliable.
*   **Requests or HTTPX:** For external API calls. Don’t let the LLM make direct HTTP calls unless necessary. It’s safer to have your code handle the API requests and pass the results to the LLM.

## 3. Step-by-Step Workflow Construction

Let’s build a practical example: An agent that monitors a news site, extracts relevant articles, and summarizes them for a newsletter.

### Step 1: Data Ingestion (The Perception Layer)

I start with a simple Python script that scrapes the target website. I use `BeautifulSoup` for HTML parsing. The key here is to clean the data *before* it reaches the LLM. LLMs are expensive and slow; sending them raw HTML is wasteful.

```python
import requests
from bs4 import BeautifulSoup

def fetch_article(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    # Extract only the main content, not the nav or ads
    content = soup.find('div', class_='article-body').get_text()
    return content
```

### Step 2: Structured Extraction (The Reasoning Layer)

Now, I pass the cleaned text to an LLM. But I don’t just ask for a summary. I ask for a structured JSON object. This is crucial for downstream processing.

```python
from langchain.prompts import ChatPromptTemplate
from langchain.chat_models import ChatOpenAI
from pydantic import BaseModel, Field

class ArticleSummary(BaseModel):
    title: str = Field(description="The headline of the article")
    key_points: list[str] = Field(description="A list of 3-5 key takeaways")
    sentiment: str = Field(description="Positive, Negative, or Neutral")

# Create a prompt that enforces the schema
prompt = ChatPromptTemplate.from_template("""
You are an expert editor. Analyze the following article text and extract the requested information.
Return ONLY valid JSON matching the schema.

Text: {content}
""")

# Chain it together
chain = prompt | ChatOpenAI(temperature=0) | ArticleSummary
result = chain.invoke({"content": fetch_article("https://example.com/article")})
```

Notice the `temperature=0`. For extraction tasks, you want determinism, not creativity. A high temperature might make the LLM invent key points that aren’t in the text.

### Step 3: Action and Output (The Execution Layer)

Once I have the structured data, I can do whatever I want with it. I might format it into an HTML email, save it to a database, or push it to a Slack channel. Because the data is structured, this step is predictable and easy to debug.

## 4. Handling Failures: The "Retry" Logic

AI agents are probabilistic. They fail. Sometimes the LLM returns malformed JSON. Sometimes the API times out. My workflow includes a retry mechanism with exponential backoff.

If the JSON parsing fails, I don’t just crash. I log the error, wait a few seconds, and try again. I also include a "fallback" prompt that asks the LLM to correct its own output if it detects a schema violation. This self-correction loop significantly improves reliability.

## 5. One Honest Limitation: Context Window Costs

The biggest trade-off in agent workflows is cost vs. context. As you add more steps and more data to the context, the cost per request increases exponentially. I’ve learned to be ruthless about what I include in the context.

If I’m analyzing a 100-page document, I don’t send the whole document to the LLM. I use a "RAG" (Retrieval-Augmented Generation) approach, where I only send the most relevant chunks. This keeps costs down and reduces hallucinations, but it adds complexity to the retrieval step. You have to balance the accuracy of the retrieval with the simplicity of the workflow.

## Conclusion

Building AI agent workflows is less about writing clever prompts and more about engineering a reliable pipeline. By decomposing tasks, enforcing structured outputs, and handling failures gracefully, you can build systems that work consistently. Start simple, test each step in isolation, and only then chain them together. The magic isn’t in the AI; it’s in the architecture.
