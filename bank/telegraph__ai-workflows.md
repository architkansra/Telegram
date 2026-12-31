# AI workflows

# AI Workflows: A Practitioner's Blueprint

In my experience, a robust AI workflow begins with a clearly defined task and a set of constraints. I treat each step as a repeatable module that can be composed, tested, and versioned.

**Step 1 – Scope the work**  
I write a short specification that lists the desired output format, required fields, and any domain‑specific rules. For example, when generating product descriptions I require exactly three sentences, each under 20 words, and a list of five bullet points.

**Step 2 – Select the model and access method**  
I usually call a large language model via a cloud API. The OpenAI API (gpt‑4) is my default because it offers a straightforward REST endpoint and a Python client. I keep the API key in an environment variable and load it with `os.getenv`. For more control over prompting, I wrap the call in a LangChain `LLMChain`, which lets me chain prompts and output parsers.

**Step 3 – Craft the prompt**  
I build the prompt as a single string that includes:
- The task description.
- The constraint list (e.g., “output must be a JSON object with keys `title`, `summary`, `tags`”).
- A temperature setting (0.6–0.8) to balance creativity and determinism.
- A maximum token limit (500) to keep costs predictable.

**Step 4 – Execute the call**  
I use the following Python snippet:

```python
import os
import openai
import json
import pandas as pd

openai.api_key = os.getenv("OPENAI_API_KEY")

def query_model(prompt, model="gpt-4", temperature=0.7, max_tokens=500):
    response = openai.Completion.create(
        engine=model,
        prompt=prompt,
        temperature=temperature,
        max_tokens=max_tokens,
        top_p=1.0,
        frequency_penalty=0.0,
        presence_penalty=0.0,
    )
    return response.choices[0].text.strip()
```

The call typically returns within 1.5 seconds and costs about $0.02 per 1,000 tokens.

**Step 5 – Parse and store**  
I feed the raw text into a parser that attempts to extract the expected JSON structure. If parsing succeeds, I append the result to a Pandas DataFrame; otherwise I flag the row for manual review. This step ensures that downstream processes (e.g., batch export to CSV) receive clean data.

**Step 6 – Iterate when needed**  
When the output does not satisfy the constraints, I adjust either the prompt wording or the model parameters and repeat the call. In practice, I rarely exceed five iterations before reaching a satisfactory result.

**Toolchain summary**  
- **Prompt editor:** VS Code with a Markdown template.  
- **Execution environment:** Docker container based on Python 3.11, mounted to the API credentials.  
- **Monitoring:** Simple logging to a file, with a timestamped entry for each request and response size.  
- **Version control:** Git repository for prompt files and scripts, enabling rollback of workflow changes.

**One honest limitation**  
The main trade‑off is the need for manual verification of the model’s output. Even with careful prompting, the model can produce plausible‑looking but factually inaccurate content, which means I must allocate additional time for a human review step. This extra effort offsets some of the speed gains from automation, especially when the volume of generated items is high.

By structuring the workflow this way — defining clear success criteria, using a consistent API client, parsing results into a structured table, and budget
