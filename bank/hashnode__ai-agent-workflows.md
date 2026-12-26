# AI agent workflows

# Building Timeless AI Agent Workflows

I design AI agent workflows that run reliably for months without updates. My current stack includes Python 3.11, LangChain 0.0.312, Docker, and a 8‑core CPU with 32 GB RAM. I run each workflow inside a Docker container built from the `python:3.11-slim` image.

## Step‑by‑step workflow

1. **Define the objective** – I write a concise task description, e.g., “generate a 1500‑word article on sustainable finance”.  
2. **Select the language model** – I use OpenAI’s GPT‑4 model via the OpenAI API, limiting each request to 500 tokens.  
3. **Set up the environment** – I create a Dockerfile that installs `langchain`, `requests`, and `pandas`. I mount a persistent volume for input/output files.  
4. **Build the pipeline** – The pipeline consists of five deterministic steps:  
   - **Input parsing** – a Python function that extracts the topic and any constraints.  
   - **Prompt construction** – I format a prompt that includes the topic, a token limit of 500, and a required output format (JSON list of sections).  
   - **LLM call** – I send the prompt to the API and wait for a response, setting a timeout of 10 seconds.  
   - **Validation** – a regex check ensures the response contains exactly three sections, each with 150‑200 words.  
   - **Post‑processing** – I convert the JSON into markdown, add a table of contents, and write the file to the mounted volume.  

Each cycle consumes roughly 8 seconds of compute time on my machine, and I allow a maximum of three retries if validation fails.

## Concrete example

I built a content‑generation agent that processes a list of topics from a CSV file. For each row:

- The input parser reads the topic and a word‑count target.  
- The prompt asks the model to produce an outline with three bullet points, each limited to 150 words.  
- The LLM returns a JSON array; my validation step checks that the array length is three and that each element’s token count is under 500.  
- If validation passes, the post‑processing step expands each bullet into a full paragraph, respects the target word count, and saves the markdown file with the same base name as the CSV row.

The agent processes 20 topics per hour on my hardware, with an average latency of 9 seconds per topic.

## Honest limitation

The main trade‑off is latency versus reliability. When the LLM returns ambiguous instructions, the validation step may fail repeatedly, causing the agent to loop and consume additional compute. To mitigate this, I cap retries at three and log each failure for later review, but the overall throughput drops by about 15 % during high‑complexity tasks.
