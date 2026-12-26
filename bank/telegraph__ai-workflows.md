# AI workflows

# AI Workflows: A Practitioner's Guide

## Defining the Problem  
I start by writing a concise problem statement and selecting measurable metrics. For a classification task, I choose accuracy, precision, recall, and F1‑score as primary metrics, and I document the target threshold (e.g., F1 ≥ 0.85). This clarity guides every subsequent step.

## Data Acquisition  
I pull data from three sources:  
- Public CSV files hosted on a government portal (≈ 200 k rows).  
- An internal REST API that returns JSON payloads (≈ 50 k rows per day).  
- A relational database queried with SQLAlchemy (≈ 10 k rows).  

I use Python’s `requests` library for API calls, `pandas.read_csv` for CSVs, and `SQLAlchemy` for database extracts. All raw files are stored in an S3 bucket with versioning enabled.

## Cleaning and Exploration  
My cleaning pipeline runs in a Jupyter notebook and includes:  
1. Removing rows with more than 30 % missing values.  
2. Imputing missing numeric fields with the median (pandas `fillna`).  
3. Converting categorical variables to integer codes using `OrdinalEncoder`.  
4. Generating descriptive statistics (`df.describe()`) and correlation heatmaps (`seaborn.heatmap`).  

The entire process typically consumes 15 hours of my time per project.

## Feature Engineering  
I create new features such as:  
- Interaction terms (`df['age_income'] = df['age'] * df['income']`).  
- Temporal aggregates (rolling means over 7‑day windows) derived from timestamp columns.  

I employ `sklearn.preprocessing.PolynomialFeatures` for degree‑2 expansions and `Featuretools` for automated feature synthesis. The final feature set contains 128 columns.

## Train‑Test Split  
I split the data with `sklearn.model_selection.train_test_split`, using a fixed `random_state=42` to ensure reproducibility. The default split is 80 % training and 20 % validation.

## Model Selection and Training  
My baseline model is a logistic regression (scikit‑learn) trained for 100 epochs with L2 regularization (C = 1.0). I then experiment with XGBoost (max_depth = 6, learning_rate = 0.1) and a simple feed‑forward network built in TensorFlow/Keras (hidden layers: 128, 64 units; batch size = 32; epochs = 50).  

Training on a single RTX 3080 GPU takes roughly 4 hours for the neural network and 30 minutes for XGBoost. I log each run with MLflow, recording parameters, metrics, and artifact URLs.

## Evaluation  
I evaluate models using 5‑fold cross‑validation on the training set and report the mean F1‑score. The best‑performing model (XGBoost) achieves an F1 of 0.87, surpassing the baseline logistic regression (F1 = 0.78). I store the final model artifact in the S3 bucket and register it in MLflow.

## Deployment  
I containerize the chosen model with Docker, using a Python 3.11 base image and installing `tensorflow==2.13`, `flask`, and `gunicorn`. The Dockerfile copies the serialized model (`model.pkl`) and the FastAPI entrypoint. I push the image to Amazon ECR and deploy it on an EC
