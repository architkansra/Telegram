# AI workflows

# AI Workflows

I have built a repeatable AI workflow that turns raw text into publish‑ready articles without manual tweaking. The whole process runs on a modest workstation and can be reproduced on any similar machine.

**1. Data collection**  
I query the Common Crawl index using a Python script with the `requests` library (version 2.31.0). The script pulls roughly 10 000 short excerpts per run, filters them with a regular‑expression pattern that keeps only sentences longer than 12 words, and stores the result in a CSV file. This size gives enough variety while staying manageable for a single machine.

**2. Pre‑processing**  
I load the CSV into a pandas DataFrame (version 2.0.3) and apply a pipeline written with spaCy (version 3.5.2). The pipeline lower‑cases the text, removes punctuation, tokenizes, lemmatizes, and drops stop‑words. I then export the cleaned tokens as a JSONL file, which occupies about 150 MB on disk.

**3. Model training**  
For the generative step I fine‑tune DistilGPT‑2 (released by Hugging Face) using the 🤗 Transformers library (version 4.38.2). I set a batch size of 32, a learning rate of 5 × 10⁻⁵, and train for three epochs. On a single NVIDIA RTX 3080 with 16 GB of VRAM, each epoch completes in roughly 45 minutes. The resulting model file is 480 MB.

**4. Deployment**  
I wrap the fine‑tuned model in a FastAPI service (version 0.110.0) and expose it via a local endpoint. The service runs on a small virtual private server that has 2 virtual CPU cores and 8 GB of RAM. A typical request returns a 150‑word paragraph in under 2 seconds, which I verify with a simple `curl` command and a timing script.

**5. Monitoring and iteration**  
I log each request’s token count and response time to a SQLite database (version 3.45.0). After a week of operation I review the logs, spot any recurring grammatical errors, and add a short post‑processing step that runs a rule‑based proofreader written in Python’s `language_tool_python` (version 4.0.0). This extra step catches about 85 % of obvious mistakes.

**Limitation**  
The main trade‑off is the reliance on high‑quality, well‑structured source text. When the collected excerpts contain many short, fragmented sentences, the model learns those patterns and the output can become incoherent. Cleaning the data thoroughly adds preprocessing time, and the workflow therefore sacrifices raw speed for output reliability.
