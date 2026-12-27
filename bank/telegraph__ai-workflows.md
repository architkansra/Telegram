# AI workflows

# My AI Workflow: A Step-by-Step Blueprint

I begin every project by gathering raw data in a Google Sheets file, where I tag each record with a unique ID and a brief description. For a typical text classification task, I allocate 30 minutes to label 2,000 images using the LabelImg tool, then export the annotations as a CSV file.

Next, I move the data into a PostgreSQL database. I write a Python script with pandas that removes rows containing more than 10 % missing values and creates an 80/20 train‑validation split. The script logs the number of rows processed—usually around 15,000—to a text file for audit purposes.

For preprocessing, I apply TF‑IDF vectorization to the text columns, setting the maximum feature count to 5,000. I also normalize numeric fields using MinMax scaling, which keeps all values between 0 and 1. This step takes roughly 5 minutes on my workstation.

Model selection follows. I start with a scikit‑learn RandomForest classifier, configuring 200 trees and a maximum depth of 15. I then experiment with a DistilBERT model from HuggingFace, using the default tokenizer and a sequence length of 128 tokens. I measure performance with the F1 score: RandomForest reaches 0.79, while DistilBERT achieves 0.87, so I select the latter for the final model.

Training is performed on an Nvidia RTX 3080 GPU. I set the batch size to 32, the learning rate to 2e‑5, and run for 5 epochs. Each epoch completes in about 12 minutes, giving a total training time of roughly an hour. I monitor loss with TensorBoard, noting a steady decline without any spikes.

After training, I evaluate the model on the validation set. I compute precision, recall, and generate a confusion matrix. The model misclassifies roughly 5 % of the validation examples, mainly on the minority class. I export the trained DistilBERT model as an ONNX file for portability.

Deployment involves containerizing the ONNX model with Docker. I write a Dockerfile that installs the necessary ONNX Runtime libraries, copies the model artifact, and sets the entrypoint to a FastAPI server. The container is then pushed to a private registry and deployed on a Kubernetes cluster with two replicas, enabling horizontal scaling.

To keep latency in check, I integrate Prometheus for metrics collection. I set an alert for average inference time exceeding 200 ms, which helps me spot performance regressions early.

**Limitation and trade‑off**  
The primary trade‑off is cost versus speed: running the DistilBERT model on a dedicated GPU instance delivers high accuracy but increases operational expenses. If budget constraints are tight, I must reduce batch size or switch to a lighter model, which lowers accuracy by about 0.05 in F1 score. This compromise forces a careful balance between resource allocation and model performance.
