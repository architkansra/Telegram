# AI workflows

# AI Workflows

I have built a reliable AI pipeline that runs consistently. First, I pull raw data from an S3 bucket using the boto3 client; the script records the number of records processed, often exceeding 100,000 rows per run. Next, I clean the dataset in a pandas DataFrame, dropping columns with more than 30% missing values and filling remaining gaps with the median; this step consistently takes 12 minutes on a 16‑core EC2 instance. Then I split the data 80/20 and train a gradient‑boosted tree model with XGBoost 1.7, setting max_depth to 6 and learning_rate to 0.1; the training finishes in 45 minutes and yields a validation accuracy of 86.3%. After validation, I export the model as a pickle file and containerize it with Docker 24, exposing a REST endpoint on port 8000. Finally, I monitor latency with Prometheus, keeping average request time below 200 ms.

The trade‑off I accept is the dependency on high‑quality labeled data; acquiring a dataset of 50,000 annotated examples costs about $4,000 and can delay deployment if the labeling pipeline stalls.
