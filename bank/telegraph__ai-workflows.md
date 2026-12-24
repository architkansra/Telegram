# AI workflows

# My AI Workflow: From Data Prep to Deployment

I begin by gathering a dataset of roughly 10,000 labeled text samples. Using Python 3.11 and pandas 2.0, I load the CSV files, drop rows with missing values (reducing the count to 9,850), and split the data 80 % for training and 20 % for validation.

**Step 1 – Data cleaning and preprocessing**  
I tokenize the text with the Hugging Face Tokenizers library (version 0.15) and apply lower‑casing, punctuation removal, and stop‑word filtering. The resulting token sequences are padded to a maximum length of 128 tokens.

**Step 2 – Feature engineering**  
For a baseline model I create TF‑IDF vectors using scikit‑learn 1.3, yielding 5,000 dimensions per document. For the deep‑learning approach I feed the raw tokens directly into a BERT‑base model (110 M parameters) via the Hugging Face Transformers library (version 4.35).

**Step 3 – Model fine‑tuning**  
I load the pre‑trained BERT checkpoint and fine‑tune it for three epochs. Each epoch runs on two Nvidia RTX 4090 GPUs, taking approximately 45 minutes per epoch. The learning rate is set to 2 e‑5 with a batch size of 16.

**Step 4 – Evaluation**  
After training, I compute accuracy, precision, recall, and F1 on the validation set. The fine‑tuned BERT model reaches 92 % accuracy, 90 % precision, 88 % recall, and an F1 of 0.89. A lighter linear‑SVM model trained on the TF‑IDF features achieves 85 % accuracy, illustrating a clear trade‑off between model size and performance.

**Step 5 – Export and containerization**  
I export the fine‑tuned model to ONNX format and wrap it in a Docker container (Docker 24) using a Python 3.11 base image. The container image is 1.2 GB in size.

**Step 6 – Deployment**  
The Docker image is pushed to a private registry and deployed on a Kubernetes cluster with autoscaling enabled. I configure a horizontal pod autoscaler that triggers at 70 % CPU utilization, ensuring the service can handle spikes without manual intervention. Monitoring is handled by Prometheus, which alerts me if latency exceeds 200 ms or error rates rise above 1 %.

**Limitation**  
The main trade‑off is cost versus latency: fine‑tuning and inference on the 110 M‑parameter BERT model require dedicated GPU resources, which increase operational expense. Switching to a smaller distilled model reduces latency and cost but lowers accuracy by roughly 5 %, a compromise I accept based on the application’s tolerance for error.
