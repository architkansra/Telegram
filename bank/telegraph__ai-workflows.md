# AI workflows

# AI Workflows

I build AI pipelines from raw data to deployed model using a repeatable, tool‑agnostic process. My typical stack includes Python 3.11, pandas 2.0, scikit‑learn 1.3, and a Jupyter notebook for experimentation. I start by pulling data through a REST API with the requests library, storing the JSON response in a CSV file. The CSV is then loaded into a pandas DataFrame; I inspect the shape (e.g., 150,000 rows, 12 columns) and immediately address missing values by filling with the median of each numeric column.

Next, I engineer features. I create a date‑derived column by extracting the year and month from a timestamp, then encode categorical variables with one‑hot encoding. This step produces a final matrix of 150,000 × 48 features. I split the data using an 80/20 ratio, reserving 30,000 rows for validation.

Model selection follows a systematic trial. I train a logistic regression baseline with a regularization strength of 0.01, achieving an accuracy of 0.84 on the validation set. I then experiment with a random forest, setting the number of estimators to 200 and max depth to 15, which bumps accuracy to 0.88 while increasing training time to roughly 45 minutes on an 8‑core CPU with 32 GB RAM.

After identifying the best model, I evaluate performance using a confusion matrix and compute the F1‑score for the positive class, which lands at 0.81. I persist the trained model as a pickle file and containerize it with Docker, specifying a base image of python:3.11‑slim and exposing port 8000 for inference requests.

Deployment is straightforward: I push the Docker image to a private registry, then launch a Kubernetes pod with a resource limit of 2 CPU cores and 4 GB memory. The service routes HTTP traffic to the model endpoint, where I test with a sample payload and verify a response time of under 150 ms.

A concrete step I follow for monitoring is logging prediction counts and latency metrics to Prometheus every minute. If the latency exceeds the 200 ms threshold for more than five consecutive minutes, an alert triggers a Slack notification.

The main limitation I encounter is the trade‑off between model complexity and computational cost. While deeper neural networks can improve accuracy by a few percentage points, they demand GPU resources that are expensive to provision and increase inference latency, which may affect real‑time applications. Balancing these factors requires careful budgeting of compute resources and may restrict the frequency of model updates.
