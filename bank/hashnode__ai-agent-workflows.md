# AI agent workflows

# Designing Reliable AI Agent Workflows

I build AI agent workflows that can handle complex tasks end‑to‑end. Below is the exact process I follow, the tools I use, the concrete numbers I track, and the single limitation I accept as part of the trade‑off.

## 1. Clarify the goal and decompose the task  
I start by writing a short brief that states the desired output in measurable terms. For example, “extract the price and product name from any product page and return a JSON object with fields `price` (float) and `name` (string).” I then list the sub‑steps: fetch the page, parse HTML, locate the price element, locate the name element, validate the values, and return the JSON.

## 2. Choose an orchestration framework  
I use **LangChain** because it provides ready‑made chains, memory, and tool integration. I install the latest stable version (`pip install langchain==0.2.5`) and create a new project directory.

## 3. Write precise prompts  
For each sub‑step I craft a prompt that includes:  
- A clear instruction (“Extract the price”).  
- An example input‑output pair (few‑shot).  
- A constraint on format (“return only a number with two decimal places”).  

I keep the token count under 150 tokens per prompt to stay within the model’s context window.

## 4. Integrate external tools  
I add three tools:  

1. **ScrapeTool** – a custom Python function that fetches a URL with `requests` and returns the page text.  
2. **RegexTool** – runs a regular‑expression search to locate price and name patterns.  
3. **ValidatorTool** – checks that the extracted price is a float between 0 and 10 000 and that the name is non‑empty.  

I register each tool with the chain and set a timeout of 5 seconds for each call.

## 5. Build the workflow logic  
My typical chain looks like this in Python:

```python
from langchain import LLMChain, PromptTemplate
from langchain.tools import PythonTool

scrape = PythonTool(name="ScrapeTool", func=scrape_page, return_value=True)
regex = PythonTool(name="RegexTool", func=extract_price_name, return_value=True)
validator = PythonTool(name="ValidatorTool", func=validate_output, return_value=True)

price_prompt = PromptTemplate(
    input_variables=["html"],
    template="Extract the product price from the following HTML snippet. Return a number with two decimal places."
)

price_chain = LLMChain(llm=llm, prompt=price_prompt, tools=[scrape, regex, validator])
```

I wrap the whole sequence in a `SequentialChain` so that each step runs only if the previous one succeeds.

## 6. Set up monitoring and logging  
I instrument the code with structured JSON logs that include:  

- `step` (e.g., "scrape", "extract", "validate")  
- `duration_ms` (measured with `time.perf_counter`)  
- `status` (`success`/`failure`)  
- `error_message` when applicable  

These logs are shipped to **ELK** (Elasticsearch, Logstash, Kibana) where I can query average latency and failure rates.

## 7. Deploy with containerization  
I containerize the service with **Docker**:

```
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app
