# AI workflows

# AI Workflows

I start by writing a concise problem statement in a markdown file, then create a data folder with raw CSV files. My typical dataset contains 150,000 rows and 25 columns. I load the data with pandas, drop rows with missing values, and cast categorical columns to the appropriate dtype.  

Next, I split the data using an 80/20 ratio, stratified by the target label, and store the splits with DVC for version control. For feature engineering I write a small Python script that adds interaction terms and applies a log transformation to skewed numeric features; the script runs in under three minutes on my workstation.  

Model training is performed with scikit‑learn’s GradientBoostingClassifier. I configure 200 estimators, a maximum depth of 6, and use early stopping with a validation set. Training on a single GPU (16 GB VRAM) takes roughly 45 minutes and yields a validation F1 score of 0.78.  

After validation, I serialize the model with joblib and push the model artifact and the preprocessing script to a GitHub repository. A GitHub Actions workflow builds a Docker image that installs the required dependencies, copies the model and data, and sets the entrypoint to a Flask API. The Docker image is tagged with a semantic version and stored in GitHub Container Registry.  

Deployment is handled by a Kubernetes cluster. I write a Helm chart that defines a Deployment, a Service, and a HorizontalPodAutoscaler based on CPU utilization. The chart also includes a ConfigMap for environment variables such as the model version and the database connection string.  

Monitoring is set up with Prometheus and Grafana. I expose a `/metrics` endpoint from the Flask app that reports request latency, error rate, and model confidence distribution. Alerts trigger when latency exceeds 200 ms or when the error rate rises above 2 % for five consecutive minutes.  

Retraining follows a weekly schedule defined by a cron job in the Kubernetes CronJob resource. The job pulls the latest data, runs the same training script, and pushes a new model version if the validation F1 improves by at least 0.02.  

**Limitation / trade‑off** – The weekly retraining schedule improves model freshness but adds compute cost; each retraining run consumes about 30 GB of GPU memory and incurs a measurable expense on the cloud bill. Balancing update frequency against cost is the primary trade‑off I manage.
