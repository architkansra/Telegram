# AI workflows

# AI Workflows

I design my AI workflows to be repeatable and transparent. My typical pipeline runs on a workstation equipped with a 16 GB NVIDIA RTX 4090 GPU, 32 GB of system RAM, and a 2 TB NVMe SSD for fast I/O. I store raw data in a PostgreSQL database that holds roughly 500 GB of structured CSV exports, and I keep versioned code in a GitHub repository.

**Step 1 – Data ingestion**  
I use pandas 2.0 to read the CSV files with `pd.read_csv('s3://bucket/raw/*.csv')`. I verify that each file contains the expected columns by checking the schema against a JSON schema file.

**Step 2 – Cleaning and sampling**  
I drop rows where the target column is null, and I apply a 10 % random sample to speed up experimentation. Missing values in categorical fields are filled with the most frequent category using `df[col].fillna(df[col].mode()[0])`.

**Step 3 – Train‑validation‑test split**  
I employ `train_test_split` from scikit‑learn 1.3, allocating 70 % for training, 15 % for validation, and 15 % for testing while stratifying on the target label to preserve class balance.

**Step 4 – Model definition**  
In PyTorch 2.2 I construct a feed‑forward network with an input size matching the number of features, a hidden layer of 128 units, and an output layer sized for the number of classes. I set the learning rate to 0.001 and use the Adam optimizer.

**Step 5 – Training loop**  
I run the training for 50 epochs, monitoring validation loss. Early stopping triggers if the validation loss does not improve for 5 consecutive epochs. Each epoch processes roughly 1 million records and completes in under 12 minutes on the GPU.

**Step 6 – Logging and version control**  
I log training and validation metrics to TensorBoard, and I commit the notebook and scripts to Git after each major change. This practice ensures that the exact code version used for a given model can be reproduced later.

**Step 7 – Containerization**  
I wrap the trained model and its inference code in a Docker 24 image based on the official Python slim variant. The Dockerfile installs the required library versions, copies the model artifact, and sets the entrypoint to a FastAPI server that listens on port 8000.

**Step 8 – Deployment**  
The Docker image is pushed to a private registry and deployed on a Kubernetes cluster. I define a Deployment with a replica count of 3, a Service of type ClusterIP, and an Ingress rule that routes traffic through an NGINX ingress controller. Resource limits are set to 4 CPU cores and 8 GB RAM per pod.

**One honest limitation**  
The main trade‑off is between flexibility and reproducibility. While automated pipelines guarantee that the same steps are executed each time, they reduce the ability to quickly experiment with ad‑hoc modifications or manual tweaks. I accept this compromise because consistent results are essential for production reliability.

Overall, my AI workflow combines well‑defined data handling, clear versioning, containerized inference, and scalable deployment, enabling me to deliver reliable models without sacrificing the core principles of reproducibility and transparency.
