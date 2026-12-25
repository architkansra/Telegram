# AI workflows

# My AI Workflow for Building and Deploying Custom Models  

I start every project by gathering raw text data from the sources I need to process. In my current use case I pull roughly **500,000** document snippets each month using a Python script that leverages **requests** and **BeautifulSoup**. The script writes the content to compressed **JSONL** files stored on a cloud bucket.

Next, I clean and structure the data. I use **pandas** to read the JSONL files, then apply a series of transformations:  
- Remove HTML tags with **BeautifulSoup**.  
- Normalize whitespace and lower‑case text.  
- Tokenize with the **SentencePiece** tokenizer that matches the one used by the base model.  

After cleaning, I split the dataset: **80 %** for training and **20 %** for validation. Each split contains about **400,000** training examples and **100,000** validation examples. I shuffle the splits with a fixed random seed to ensure reproducibility.

For model selection I choose a transformer architecture from the **Hugging Face** model hub. I typically start with **distilbert‑base‑uncased** because it offers a good balance between performance and resource consumption. When higher accuracy is required, I fine‑tune **roberta‑large** on my domain‑specific data.

Fine‑tuning proceeds on a cluster of **8 × NVIDIA V100** GPUs. I set the batch size to **32** sequences, use a learning rate of **5 × 10⁻⁵**, and train for **12** epochs. Each epoch processes roughly **10,000** sequences per GPU, giving me a total throughput of about **80,000** sequences per hour. Validation loss plateaus after the ninth epoch, so I stop training early to save compute time.

Once training completes, I evaluate the model on the held‑out validation set. I compute **accuracy**, **F1‑score**, and **perplexity**. In my latest run I achieved **92 %** accuracy and a perplexity of **12.4**, which meets the performance target for the downstream application.

Deployment is handled with **Docker** containers. I export the fine‑tuned model to the **ONNX** format, then build a lightweight inference service using **FastAPI**. The service runs on a single CPU instance with **4 vCPU** and **16 GB** RAM, handling up to **200** requests per second. I wrap the API behind **NGINX** for request routing and enable **HTTPS** for secure communication.

Monitoring is essential. I instrument the service with **Prometheus** metrics that track request latency, error rates, and GPU utilization (when applicable). Alerts trigger if latency exceeds **200 ms** or if error rates rise above **1 %**.

**Limitation and trade‑off**  
The primary trade‑off I face is between model size and inference latency. Larger models such as **roberta‑large** deliver higher accuracy but increase response time, especially on CPU‑only deployments. To keep latency within acceptable limits, I cap the model size at **1.3 B** parameters and rely on quantization techniques that reduce the footprint by roughly **30 %** without a noticeable drop in accuracy. This compromise means I occasionally sacrifice a few percentage points of performance for faster response times.
