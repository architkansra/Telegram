# AI workflows

# AI Workflows

I build end‑to‑end pipelines that turn raw data into deployed models.

**Data acquisition**  
I collect a dataset of 10,000 entries using a Scrapy spider that extracts title, body, and category fields. The raw files are stored in a PostgreSQL table for easy querying.

**Cleaning and feature engineering**  
With spaCy I lemmatize each text, remove stop words, and keep only nouns and verbs. I then apply TF‑IDF vectorization, producing a 5,000‑dimensional matrix. Numeric columns are scaled with sklearn’s StandardScaler.

**Model selection and training**  
I choose XGBoost as the core algorithm. Hyperparameters are set to max_depth=6, learning_rate=0.1, and 200 estimators. Training uses a batch size of 128 and runs for 50 epochs on a single NVIDIA RTX 3080 GPU. The training loop is orchestrated by a Python script that logs loss and accuracy to a CSV file.

**Validation and evaluation**  
The data is split 80 % for training and 20 % for validation. On the hold‑out set the model reaches 0.87 accuracy and a macro‑F1 of 0.84. I also compute a confusion matrix to verify class balance.

**Packaging and deployment**  
After training, I export the model to ONNX format and wrap it in a Docker container. The container runs FastAPI to expose a REST endpoint that accepts JSON payloads and returns predictions. I monitor request latency with Prometheus; the average response time is 120 ms for a 1‑KB payload. The system handles up to 30 concurrent requests on the same instance.

**Monitoring and maintenance**  
I set up a daily retraining job that pulls new data from the PostgreSQL table, re‑applies the same preprocessing steps, and evaluates model drift using a sliding window of the last 5,000 predictions. If the validation accuracy drops more than 5 % compared to the baseline, the pipeline automatically triggers a new training run.

**Limitation**  
The main trade‑off is the reliance on high‑quality labeled data; acquiring a robust labeled set can be costly and time‑consuming, which may limit the frequency of model updates.
