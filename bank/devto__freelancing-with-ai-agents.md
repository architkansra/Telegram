# Freelancing with AI agents

# Freelancing with AI Agents  

I have been offering AI‑driven services on freelance platforms for several years. The work is built around a repeatable workflow that lets me deliver consistent results without relying on human bandwidth alone. Below is the exact process I follow, the tools I use, the rates I charge, and the single limitation I keep in mind.

## 1. Define the Service Scope  

The first step is to decide what the client needs in concrete terms. I ask for a short brief that includes:  

- **Task description** – e.g., “Summarize 20 blog posts into a 1500‑word newsletter.”  
- **Output format** – e.g., “Markdown file with a header, bullet points, and a conclusion.”  
- **Turnaround expectation** – e.g., “Delivery within 48 hours.”  

Having these specifics prevents scope creep and lets me estimate effort accurately.

## 2. Choose an Agent Framework  

I rely on LangChain for most projects because it provides modular components for prompt engineering, memory, and tool use. For retrieval‑augmented tasks I add LlamaIndex to fetch relevant documents from a local vector store. The stack looks like this:  

| Component | Tool | Why I chose it |
|-----------|------|----------------|
| Orchestration | LangChain | Easy to chain prompts, memory, and external APIs |
| Retrieval | LlamaIndex + Chroma | Fast vector search, open‑source, runs locally |
| LLM back‑end | OpenAI GPT‑4 (via API) | High quality, low latency, predictable cost |
| Output formatting | Python f‑strings + Jinja2 templates | Guarantees consistent markdown structure |

All of these run on a modest virtual machine with 8 GB RAM, so the cost stays low.

## 3. Build the Prompt Library  

I write a set of reusable prompts that cover common sub‑tasks: summarization, translation, data extraction, and content generation. Each prompt includes:  

- **Context instruction** – “You are a professional writer with 5 years of experience in tech journalism.”  
- **Output constraints** – “Return exactly three bullet points, each no longer than 80 characters.”  
- **Verification cue** – “After generating, check that the total word count is between 1450 and 1500.”  

Storing these prompts in a Notion database lets me version them and reuse them across clients.

## 4. Implement the Agent Workflow  

A typical workflow in code looks like this:  

```python
from langchain.llms import OpenAI
from langchain.chains import LLMChain
from llama_index.core import VectorStoreIndex, SimpleDirectoryReader

# Load documents
documents = SimpleDirectoryReader("data/").load_data()
index = VectorStoreIndex.from_documents(documents)
vector_store = index.as_query_engine()

# Define prompt
prompt = PromptTemplate(
    input_variables=["text"],
    template="Summarize the following text in 1500 words, using three bullet points:\n\n{text}"
)

# Chain
llm = OpenAI(temperature=0.2, model="gpt-4")
chain = LLMChain(llm=llm, prompt=prompt)

# Execute
def run_task(user_text):
    # Retrieve relevant docs
    context = vector_store.query(user_text)
    # Run summarization
    summary = chain.run({"text": user_text + "\n\nContext: " + context})
    return summary
```

The function `run_task` receives the client’s raw brief, pulls relevant background material, and returns the final markdown. I wrap this in a tiny Flask API so the client can trigger the job via a webhook.

## 5. Price and Billing  

I charge a flat rate of **$30 per hour of estimated runtime**. For a typical 2‑hour task, the invoice is $60. I use Stripe to collect payment before the API endpoint is called, ensuring that the work only runs after funds are confirmed. The platform I list on takes a 10 % commission, which I factor into my rates.

## 6. Quality Assurance  

Even with a well‑crafted prompt, AI agents can produce factual errors or miss nuance. To mitigate this, I run a **human‑in‑the‑loop check** on every deliverable:  

- I run a quick script that flags any sentence longer than 30 words.  
- I manually verify key statistics against the source documents.  
- I ask the client for a brief feedback note; if they request changes, I adjust the prompt and re‑run the task.

## 7. The Honest Limitation  

The trade‑off I accept is **hallucination**. The LLM may invent citations or fabricate data when the prompt does not explicitly constrain it. I compensate by always grounding the output in retrieved documents and by performing the manual verification step described above. This adds a small amount of overhead, but it preserves credibility with clients.

## 8. Scaling the Business  

To scale,
