# AI workflows

# My AI Workflow for Consistent Publishing

I start by gathering source material in a plain‑text folder, naming each file with a short descriptive tag. I then run a Python script that uses **LangChain** to chain three prompts: a summarization prompt, a style‑adjustment prompt, and a final fact‑check prompt.  

- **Summarization**: I feed the raw text (average length 1,200 words) to the GPT‑4 API with a temperature of 0.7 and a maximum of 2,048 tokens. The output is a concise 300‑word draft.  
- **Style adjustment**: The draft is passed to a second prompt that steers the tone toward a target read‑time of roughly 4 minutes. I set the token limit to 1,500 and keep the temperature at 0.6 for tighter control.  
- **Fact‑check**: The final prompt asks the model to verify each statistic against a locally stored CSV of verified sources. I limit this step to 1,024 tokens and use a temperature of 0.2 to reduce variability.  

All three prompts are executed in a single API call using the **OpenAI** “completion” endpoint, which returns a combined response in under 12 seconds on my modest GPU. The total cost per article averages about $0.018, based on the current token pricing.  

I store the input file, the three intermediate outputs, and the final article in a **SQLite** database. The database schema includes columns for the source filename, timestamps of each processing stage, token counts, and the final article ID. This structure lets me retrieve any version quickly and audit the workflow later.  

A typical execution processes around 300 articles in one run, consuming roughly 5 GPU hours and 150 GB of temporary storage. I monitor resource usage with **nvidia‑smi** and adjust the batch size to keep the GPU utilization above 70 % without causing memory swaps.  

**Limitation**: The trade‑off is that longer prompts improve factual accuracy but raise the cost per article; I must balance quality against budget constraints.
