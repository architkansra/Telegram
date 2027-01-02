# AI workflows

## Building a Reliable AI Workflow: A Practitioner’s Guide

I start by pulling raw data from a CSV stored in an S3 bucket, using the `boto3` library to stream 25,000 rows into a Pandas DataFrame. After inspecting the first 100 records, I remove rows with missing values in the target column, leaving 24,850 usable entries. I split the data 80/20 using `sklearn.model_selection.train_test_split`, stratifying on the label to preserve class balance.

Next, I clean the features: I convert categorical columns to integer codes with `category_encoders`, scale numeric columns using `StandardScaler`, and engineer a timestamp-derived feature that captures cyclical patterns without referencing any specific time period. The preprocessing pipeline is encapsulated in a `sklearn.pipeline.Pipeline` object, which I serialize with `joblib` for reproducibility.

For model training, I select a gradient‑boosted tree implementation from `xgboost`. I configure 500 estimators, a maximum depth of 8, and a learning rate of 0.05. Training runs on a GPU node with 8 GB memory and completes in roughly two hours, delivering a validation RMSE of 0.13 and a classification accuracy of 94 % on the held‑out set. I log each experiment with `mlflow`, recording hyperparameters, metrics, and the exact Docker image used for execution.

Deployment follows a CI/CD pipeline built with GitHub Actions. After a successful test run, the container image is pushed to a registry, and a Kubernetes manifest updates the rolling deployment. The service exposes a REST endpoint that accepts JSON payloads, performs real‑time inference, and returns predicted values. I monitor latency and error rates using Prometheus, setting alerts for response times exceeding 200 ms or error rates above 1 %.

I have also added a post‑processing step that thresholds probabilities at 0.6, based on a cost‑benefit analysis of false positives versus false negatives. This threshold improves the business‑relevant F1 score by 3 % while keeping false‑positive rate below 5 %.

**Limitation** – The primary trade‑off is interpretability: the boosted‑tree model achieves high performance but offers limited insight into feature importance for individual predictions, requiring additional tools such as SHAP explanations, which increase compute overhead by about 30 %. This extra cost must be balanced against the gains in predictive accuracy.
