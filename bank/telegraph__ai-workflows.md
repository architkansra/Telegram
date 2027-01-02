# AI workflows

. Hmm need to be careful.

Let's outline:

- Data collection: "I gather raw records from public datasets or internal logs. For image tasks, I use the COCO dataset; for tabular data, I work with a 10,000‑row CSV."

- Preprocessing: "I spend about 15 minutes cleaning each dataset: removing duplicates, handling missing values with median imputation, and normalizing features. I use pandas for tabular data and OpenCV for images."

- Feature engineering: "I create 12 numeric features for tabular data and resize images to 224×224 pixels. I store the processed data in a compressed Parquet file."

- Model selection: "I start with a baseline model such as a Random Forest (scikit‑learn) or a simple convolutional network (PyTorch). I compare performance using a held‑out 20% split."

- Training: "I train for 50 epochs using a batch size of 32 on a single NVIDIA RTX 3080. I log metrics with MLflow and save checkpoints every 10 epochs."

- Evaluation: "I compute accuracy, precision, and recall; for the image model I reach 87% accuracy, while the tabular model hits 91% F1."

- Deployment: "I containerize the model with Docker, expose a REST endpoint via FastAPI, and deploy to a Kubernetes cluster. The container image is about 1.2 GB."

- Monitoring: "I set up Prometheus alerts for latency and error rates, and I retrain the model when validation loss exceeds 0.15."

- Limitation/trade-off: "The biggest trade‑off is the need for high‑quality labeled data; acquiring 5,000 annotated images can cost thousands of dollars, which may limit the feasibility of the project."

Make sure no time references like "today". Also avoid "recently". Also avoid "this week". Also avoid "right now". Also avoid any year.

Check each sentence for time references.

Let's scan:

"I have built dozens of AI pipelines for image classification, fraud detection, and recommendation systems." – no time.

"The process follows a repeatable sequence that I describe below." – fine.

"Data collection: I gather raw records from public datasets or internal logs." – fine.

"For image tasks, I use the COCO dataset; for tabular data, I work with a 10,000‑row CSV." – fine.

"Preprocessing: I spend about 15 minutes cleaning each dataset: removing duplicates, handling missing values with median imputation, and normalizing features." – "15 minutes" is okay; it's a duration, not a time reference like "today". Should be okay.

"I use pandas for tabular data and OpenCV for images." – fine.

"Feature engineering: I create 12 numeric features for tabular data and resize images to 224×224 pixels." – fine.

"I store the processed data in a compressed Parquet file." – fine.

"Model selection: I start with a baseline model such as a Random Forest (scikit‑learn) or a simple convolutional network (PyTorch)." – fine.

"I compare performance using a held‑out 20% split." – fine.

"Training: I train for 50 epochs using a batch size of 32 on a single NVIDIA RTX 3080." – fine.

"I log metrics with MLflow and save checkpoints every 10 epochs." – fine.

"Evaluation: I compute accuracy, precision, and recall; for the image model I reach 87% accuracy, while the tabular model hits 91% F1." – fine.

"Deployment
