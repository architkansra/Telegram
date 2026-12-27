# AI agent workflows

## AI Agent Workflows

I have built dozens of AI agent pipelines for client projects, and I’ll walk you through the exact stack and steps I use. My goal is to keep the system reliable, cheap, and easy to debug.

**Stack**  
- Python 3.11  
- LangChain (v0.0.312) for prompt chaining and memory handling  
- OpenAI GPT‑4 (api_key stored in environment variable)  
- PostgreSQL 15 for persistent state  
- Docker Compose for container orchestration  

**Step 1 – Define the agent’s purpose**  
I write a one‑sentence description, for example “extract key insights from unstructured PDFs”. This keeps the scope tight and makes it easier to measure success.

**Step 2 – Build the prompt skeleton**  
I create a prompt template that takes three inputs: `context`, `question`, and `memory`. I store the template as a Python string and load it with `PromptTemplate` from LangChain. Example:

```python
from langchain.prompts import PromptTemplate

prompt = PromptTemplate(
    input_variables=["context", "question", "memory"],
    template="Given the following context: {context}\nQuestion: {question}\nMemory: {memory}\nAnswer concisely."
)
```

**Step 3 – Choose a language model**  
I use GPT‑4 via the OpenAI API. I set `max_tokens=256` and `temperature=0.2` to keep costs low while preserving quality. The call looks like:

```python
import os, openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def call_gpt4(prompt_text):
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role": "user", "content": prompt_text}],
        max_tokens=256,
        temperature=0.2,
    )
    return response.choices[0].message["content"]
```

**Step 4 – Add memory for context continuity**  
I use LangChain’s `ConversationBufferMemory` to retain the last three exchanges. This lets the agent refer back to earlier parts of the conversation without re‑processing the entire history.

```python
from langchain.memory import ConversationBufferMemory

memory = ConversationBufferMemory(memory_key="memory", return_messages=True)
```

**Step 5 – Wire the components together**  
I instantiate a `LLMChain` that ties the prompt, model, and memory:

```python
from langchain.chains import LLMChain

chain = LLMChain(llm=ChatOpenAI(model="gpt-4", openai_api_key=os.getenv("OPENAI_API_KEY")),
                 prompt=prompt,
                 memory=memory)
```

**Step 6 – Orchestrate with a simple script**  
A Python script drives the workflow:

```python
def run_agent(pdf_path):
    # 1. Extract text (using PyPDF2)
    text = extract_text(pdf_path)  # returns a string

    # 2. Split into chunks (LangChain TextSplitter)
    splitter = CharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.create_documents([text])

    # 3. Build context string
    context = "\n".join([c.page_content for c in chunks])

    # 4. Ask the agent
    question = "What are the main takeaways?"
    answer = chain.run(context=context, question=question)

    return answer
```

**Step 7 – Persist results**  
After the agent returns an answer,
