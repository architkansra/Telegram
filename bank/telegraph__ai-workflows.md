# AI workflows

# AI Workflows: A Practitioner's Blueprint

I start every project by pulling the raw dataset from a reliable source. A typical file is a 10,000‑row CSV stored in a cloud bucket; I retrieve it with the `aws s3 cp` command, which completes in under a minute on a standard internet connection.

Once the file is local, I load it into a JupyterLab notebook using pandas. The `read_csv` call reveals a size of 12 MB, and I immediately drop rows where the `value` column is missing, reducing the frame to 9,850 rows. I then split the data with `train_test_split`, allocating 80 % for training and 20 % for validation; the resulting arrays each contain roughly 7,900 and 1,960 rows respectively.

For model selection I reach for a transformer from Hugging Face. I instantiate `DistilBertForSequenceClassification` with the `distilbert-base-uncased` checkpoint. My fine‑tuning script sets a batch size of 32, a learning rate of 2e‑5, and runs for exactly three epochs. The training loop logs loss values that drop from 0.68 to 0.21 over the course of the run, and the final validation accuracy climbs to 87 %.

After training, I serialize the model with `model.save_pretrained("./models/")`. The saved directory occupies about 450 MB on disk. To serve predictions, I wrap the model in a lightweight FastAPI application. The service runs inside a Docker container based on `python:3.11-slim`. Inside the container I install the required packages – `fastapi`, `uvicorn`, and `transformers` – using pip, and I expose port 8000. The container is limited to 4 GB of RAM, which keeps the memory footprint modest while allowing smooth inference for batches of up to 64 requests.

Monitoring is built into the pipeline. I log each request’s latency with `time.time()`, and I store the results in an InfluxDB bucket for later analysis. The average response time for a single sentence is 120 ms, while processing a batch of 32 sentences averages 350 ms.

**Limitation and trade‑off**  
The most noticeable limitation is the latency increase when I expand the model’s context window beyond 512 tokens. Extending the window improves contextual understanding but pushes the average response time to over 500 ms, which can hinder real‑time applications. To maintain acceptable speed I must accept a slight reduction in contextual depth, balancing accuracy against responsiveness.
