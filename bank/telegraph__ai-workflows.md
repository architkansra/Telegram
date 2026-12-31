# AI workflows

# AI Workflows

I have built a reliable AI workflow that moves data from ingestion to model inference and back to storage.

I start by loading raw CSV files into a Pandas DataFrame, then I clean the data with a custom script that removes rows with missing values and standardizes column names. The script runs on a 2 GB RAM allocation per data chunk, which keeps memory usage predictable.

Next, I preprocess the text for the model. I tokenize the content with the Hugging Face Tokenizers library, truncate each piece to 500 tokens, and store the embeddings in a Chroma vector database. This step typically takes 12 seconds for a 10 MB batch on my Nvidia RTX 4090 GPU.

After preprocessing, I chain the prompts using LangChain. I create a prompt template that includes a system instruction, a context block retrieved from Chroma, and a user question. The temperature is set to 0.7, and I enable a maximum token limit of 1500. I run the model through the OpenAI API, which returns results in an average of 0.8 seconds per request.

Finally, I post‑process the output. I parse the JSON response, extract the answer field, and write it back to a PostgreSQL database. I also log latency metrics to a Prometheus endpoint, where I see a median latency of 1.2 seconds for the full pipeline.

The main trade‑off I face is cost versus throughput. Running the GPU at full capacity yields high throughput—about 5,000 tokens per minute—but each inference hour costs roughly $2.50, which limits how frequently I can process large batches without inflating expenses.
