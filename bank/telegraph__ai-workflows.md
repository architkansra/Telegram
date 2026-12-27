# AI workflows

# My AI Workflow Blueprint

I have built a repeatable AI workflow that turns raw data into a deployed model without relying on fleeting trends. The process is broken into eight concrete steps, each documented with the tools, numbers, and actions I use.

## 1. Define the objective and data scope  
I start by writing a one‑sentence goal, for example “predict churn probability for subscription users.” I then list the data sources I need, such as “10,000 anonymized user records from the CRM and 5,000 labeled support tickets.” This clarity prevents scope creep later.

## 2. Collect the data  
I use Python scripts with the `requests` library to pull data from three REST APIs, storing each response in a CSV file. For the support tickets, I employ a web‑scraping tool (BeautifulSoup) to extract the text and metadata, resulting in a combined dataset of 15,000 rows.

## 3. Clean and preprocess  
My preprocessing pipeline runs in a Jupyter notebook. First, I remove duplicate rows (dropping 300 entries). Next, I tokenize the text using the `spaCy` library, converting each document into a list of tokens. I also encode categorical fields with `OneHotEncoder`, which expands the feature space by an average of 12 columns per categorical variable. The final training set contains 14,650 rows and 85 columns.

## 4. Choose a model  
I select a pre‑trained BERT‑base model from the Hugging Face hub, loading it with the `transformers` library (version 4.35). For fine‑tuning, I use the `Trainer` API, setting the learning rate to 2e‑5 and training for three epochs. The GPU I allocate is an NVIDIA RTX 3080, which reduces each epoch’s runtime to roughly 12 minutes.

## 5. Train and track experiments  
I launch training via a Docker container that includes `python:3.11-slim`, the required libraries, and a `requirements.txt` file. To monitor progress, I log each run to Weights & Biases, noting the loss curve and GPU utilization (average 78% across epochs). After three epochs, the model reaches a validation accuracy of 92.3% and an F1‑score of 0.89 for the churn class.

## 6. Evaluate and validate  
I split the remaining data (20% of the original set) into a hold‑out test set. Using scikit‑learn, I compute a confusion matrix, precision, recall, and ROC‑AUC. The ROC‑AUC stands at 0.94, indicating strong separability. I also perform a calibration test with `calibration_curve`, observing a maximum deviation of 0.02.

## 7. Deploy the model  
I export the fine‑tuned model to a TorchScript file and wrap it in a FastAPI service. The service runs inside a Docker image (size 1.2 GB) that I push to a private registry. The API endpoint accepts a JSON payload with 85 features and returns a churn probability in under 150 ms per request, measured on the same RTX 3080 GPU.

## 8. Monitor and update  
Once live, I enable Prometheus to scrape latency and error metrics from the FastAPI container. Alerts trigger if the 95th‑percentile latency exceeds 200 ms or if the error rate rises above 0.5%. I schedule a weekly retraining job that pulls the latest labeled data, re‑runs the pipeline, and redeplo
