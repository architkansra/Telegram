# AI workflows

# AI Workflows

I design AI workflows that move data from raw sources to deployed models, using reproducible tools and clear steps.

## Data acquisition  
I pull data from APIs, databases, or CSV files. For example, I query a PostgreSQL database with psycopg2 or download a public dataset via wget.

## Storage  
I store intermediate files in a cloud bucket (e.g., AWS S3) and version them with DVC, which tracks changes to data and code.

## Preprocessing  
I write Python scripts using pandas for cleaning, and I normalize features with scikit‑learn's StandardScaler. I also handle missing values by imputing with the median.

## Experiment tracking  
I log parameters, metrics, and artifacts in MLflow; each run receives a unique run ID. This lets me compare different model configurations side by side.

## Model selection  
I try a handful of algorithms — logistic regression, random forest, and a small PyTorch neural net — each trained for 50 epochs with a batch size of 32. I use early stopping based on validation loss.

## Evaluation  
I split data with an 80/20 stratifiable split, compute accuracy, precision, recall, and use cross‑validation to estimate variance. I store evaluation results in a CSV file for later review.

## Deployment  
I export the trained model as an ONNX file, then containerize it with Docker. The container runs behind a FastAPI endpoint on a Kubernetes cluster, scaled horizontally to handle load.

## Monitoring  
I set up Prometheus alerts for latency and error rates, and I log predictions to a BigQuery table for drift detection. Weekly I review a dashboard that shows prediction distribution and model confidence.

## One honest limitation  
The biggest trade‑off is the need for labeled data; acquiring a robust labeled dataset can be costly and time‑consuming, which may limit the speed at which I can iterate on new models.
