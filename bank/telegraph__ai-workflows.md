# AI workflows

# My AI Workflow for Reliable Content Generation

In my practice I build an AI pipeline that turns raw ideas into polished articles without manual rewriting. The system runs on a workstation with an NVIDIA RTX 4090 GPU, 64 GB of RAM, and a 2 TB SSD. I store all components in a Git repository and containerize the environment with Docker to ensure reproducibility.

**Step 1 – Data collection**  
I run a Python script that pulls 500 KB of text per execution from a curated list of reference sites using the `requests` library. The script parses the HTML with `BeautifulSoup`, extracts the main article body, and saves the result as a JSON file. A typical run processes 200 files, yielding 100 MB of raw text.

**Step 2 – Pre‑processing**  
I load the JSON files into a pandas DataFrame and apply the following transformations:  
- Remove HTML tags and boilerplate using a regex pattern.  
- Tokenize sentences with the `nltk` Punkt tokenizer.  
- Lemmatize words using `spaCy`’s English model.  
The cleaned corpus contains roughly 95 % of the original word count and is saved as a single `cleaned_corpus.txt` file (≈85 MB).

**Step 3 – Model selection and prompting**  
I experiment with two models:  
- OpenAI’s `gpt‑4o` accessed via the official API (cost ≈ $0.02 per 1 000 tokens).  
- A locally hosted LLaMA 2 7B model run in a Docker container with a batch size of 8.  

For each article I craft a prompt that includes:  
1. A clear role description (“You are a professional journalist”).  
2. Desired word count (target ≈ 800 words).  
3. A list of key points to cover, derived from the cleaned corpus.  

**Step 4 – Generation**  
Using the OpenAI API, I send the prompt with a `max_tokens` limit of 3500, which yields an output of about 800 words in 1.2 seconds on average. The locally hosted model takes 4.5 seconds per article on the same hardware, but costs no API fees.

**Step 5 – Post‑processing**  
I run a script that:  
- Checks readability with the `textstat` library; if the Flesch‑Kincaid grade exceeds 12, I adjust sentence length.  
- Verifies citation placeholders are present; missing citations are auto‑filled from a reference database.  
- Performs a final spell‑check using `language‑tool‑python`.  

The final article is exported as a Markdown file and automatically pushed to a GitHub repository via a webhook, triggering a CI pipeline that validates formatting and publishes to the online platform.

**Step 6 – Monitoring and iteration**  
I monitor key metrics through a Grafana dashboard:  
- Average generation time (target < 2 seconds).  
- Cost per article (target < $0.05).  
- Error rate after post‑processing (target < 1 %).  

When a metric drifts, I adjust the prompt or switch between the API and the local model.

**Limitation and trade‑off**  
The main trade‑off is the balance between speed and cost: the API delivers the fastest results but adds per‑token expense, whereas the local model reduces cost but increases latency and requires more manual tuning of parameters. I mitigate this by
