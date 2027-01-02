# AI agent workflows

## Building AI Agent Workflows That Stand the Test of Time

I design AI agent workflows that remain reliable whether they are read tomorrow or years from now. My typical setup runs on a modest cloud VM with 2 CPU cores, 8 GB RAM, and a PostgreSQL instance for persistent state.

**Step 1 – Define the agent’s purpose**  
I start by writing a concise purpose statement, for example “summarize product reviews into a list of key pros and cons.” This clarity guides every later decision.

**Step 2 – Choose the language model**  
I call the LLM via its API, using a stable version that does not change its interface. In my code I keep the API key in an environment variable and reference it like `os.getenv("OPENAI_API_KEY")`. I allocate a maximum token budget of 1500 tokens per request to control cost.

**Step 3 – Write a prompt template**  
I craft a prompt that includes placeholders such as `{input_text}`. The template looks like:

```
You are a helpful assistant. Given the following text, extract the main advantages and disadvantages. Return a JSON array with two keys: "pros" and "cons".
{input_text}
```

I test the prompt with 10 sample inputs and verify that the JSON output is valid 95 % of the time.

**Step 4 – Orchestrate with LangChain**  
I use LangChain to chain the prompt with a simple Python function that validates the JSON response. The chain looks like:

```python
from langchain import PromptTemplate, LLMChain
from langchain.llms import OpenAI

prompt = PromptTemplate.from_template(open("prompt.txt").read())
llm = OpenAI(model="gpt-4", openai_api_key=os.getenv("OPENAI_API_KEY"))
agent = LLMChain(prompt=prompt, llm=llm)
```

**Step 5 – Capture input and output**  
I log every request and response to a PromptLayer dashboard, storing the request ID, input length, output token count, and execution time. The logs are written to a MySQL table with columns `id BIGINT AUTO_INCREMENT PRIMARY KEY`, `requested_at TIMESTAMP`, `input_text TEXT`, `output_json TEXT`, `latency_ms INT`.

**Step 6 – Execute downstream actions**  
If the JSON contains at least one "pros" item, I trigger an email summary using SendGrid. The email payload includes the extracted pros and cons, and I set a rate limit of 100 emails per hour to avoid throttling.

**Step 7 – Monitor and iterate**  
I run a background worker that checks the average latency every 5 minutes. If latency exceeds 300 ms, I reduce the token budget to 1000 tokens or switch to a smaller model.

### Honest limitation

The main trade‑off I face is flexibility versus latency. Adding richer reasoning steps—such as chain‑of‑thought prompts or external tool calls—improves accuracy but pushes average latency above 500 ms, which may be unacceptable for real‑time user interactions. I accept this limitation by keeping the core workflow lightweight and reserving complex reasoning for batch‑oriented tasks.
