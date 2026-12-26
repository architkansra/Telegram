# AI workflows

# My AI Workflow: From Data to Deployment

I begin by gathering a representative dataset. Using a Python script I pull 10,000 images from a public API, verify each file with Pillow, and store the collection in an S3 bucket. The script logs the total size (≈ 12 GB) and the number of files processed.

Next, I preprocess the images. I resize every picture to 256 × 256 pixels with OpenCV, convert them to RGB, and apply mean‑std normalization. The cleaned dataset is written to TFRecord files, which together occupy about 9 GB and enable efficient streaming during training.

For model selection I choose a pretrained ResNet‑50 from the Hugging Face Hub. I load the weights in PyTorch 2.0, replace the final classification layer to match my number of classes, and freeze the early layers. This gives me a baseline that already understands general visual features.

Training is orchestrated inside a Docker container that includes PyTorch 2.0, CUDA 12, and cuDNN 8. I allocate a single GPU with 16 GB of VRAM. The training loop runs for 30 epochs with a batch size of 64, a base learning rate of 0.001, and cosine annealing for the learning rate schedule. I monitor the loss and accuracy in TensorBoard; after 30 epochs the top‑1 accuracy on a held‑out set of 2,000 images reaches 87 %.

Once training is complete I export the model to ONNX format. The ONNX file is then packaged into a lightweight Docker image based on the official FastAPI image. I deploy the container to a Kubernetes cluster, exposing the model through a REST endpoint. The service scales horizontally, and I configure horizontal pod autoscaling based on CPU utilization.

Monitoring follows deployment. I log each request’s latency and record an average of 120 ms with a 99.5 % success rate. Errors are captured in a Prometheus alert that triggers if the error rate exceeds 0.5 % over a five‑minute window.

**Limitation and trade‑off**  
Fine‑tuning the ResNet‑50 improves accuracy but adds roughly 15 % latency compared to the untuned model. This trade‑off forces me to balance response time against predictive performance when deciding whether to deploy the model in latency‑critical applications.
