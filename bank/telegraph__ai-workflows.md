# AI workflows

# My AI Workflow

I start by gathering raw data from three sources: a CSV export from a relational database, an API feed of public statistics, and unstructured text logs from a web server. The CSV contains about 12,000 rows, the API returns 2,500 records per day, and the logs generate roughly 15,000 lines daily.

I run a Python script that uses pandas to concatenate the datasets, then a custom cleaning function that removes rows with missing values, which reduces the dataset to 11,800 usable entries. I split the data 80/20 using scikit‑learn's `train_test_split`, reserving 2,360 samples for validation.

Model training is performed in a Docker container with a CUDA‑enabled GPU; the training completes in about 2.5 hours and yields a model with 95% accuracy on the validation set. After training, I package the model with Flask for a REST API, and deploy it on a Kubernetes cluster using Helm charts. Monitoring is handled by Prometheus, which alerts me if latency exceeds 200 ms or error rate goes above 1%.

A trade‑off I accept is the need for high‑quality labeled data; without it, accuracy drops sharply, so I must allocate time each week to manually review and label a subset of the data.
