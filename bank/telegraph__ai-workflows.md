# AI workflows

# AI Workflows

I have built a repeatable AI workflow that I run on a laptop with 16 GB RAM and an 8 GB NVIDIA GPU. The process is divided into three clear phases, each with its own set of tools and measurable steps.

**1. Data collection and cleaning**  
- I pull raw logs from three external APIs, which together provide roughly 1.2 million records per month.  
- Using Python 3.11 and the pandas 2.0 library, I script a cleaning pipeline that removes duplicate rows (average 3 % of the dataset) and standardises timestamp formats.  
- The cleaned dataset is stored as a compressed Parquet file (≈ 450 MB) on a local SSD, enabling load times under 10 seconds.

**2. Model training and evaluation**  
- I split the data 80 % for training and 20 % for validation, then run a gradient‑boosted tree model with scikit‑learn 1.3.  
- Training consumes about 2 hours on the GPU and yields a validation accuracy of 87.4 %.  
- I log each run with a simple JSON file that records the hyperparameters, training time, and accuracy, allowing me to compare iterations at a glance.

**3. Deployment and monitoring**  
- The trained model is exported as a ONNX file (≈ 2 MB) and served through a lightweight FastAPI container.  
- The container runs on a modest cloud VM with 2 vCPU and 4 GB RAM, handling an average of 150 requests per minute.  
- I set up a basic health‑check script that pings the endpoint every 5 minutes and writes latency metrics to a CSV file for trend analysis.

**Honest limitation**  
The main trade‑off is the time required to refresh the training dataset; adding more recent records improves model relevance but extends the cleaning and training phases by roughly 30 % per 250 k new rows, which can delay iteration cycles.
