# AI workflows

# Crafting a Robust AI Workflow

I begin by pulling a curated dataset of 12,000 labeled images from a public repository and storing the raw files in an AWS S3 bucket. The labels are verified in Labelbox, giving me a clean 10,800‑image training set and a 1,200‑image validation set.

Next, I preprocess the data with Python and pandas. I resize each image to 224 × 224 pixels, normalize the pixel values to the range [0, 1], and augment the training set using Albumentations, applying random rotations of ±15°, horizontal flips, and color jitter. This pipeline runs in a Jupyter notebook and outputs TFRecord files for efficient ingestion.

For model selection I choose a ResNet‑50 architecture implemented in TensorFlow 2.x. I load the pretrained weights, replace the final dense layer with a 1,000‑class output, and freeze the first 30 layers to preserve low‑level features. The model is compiled with the Adam optimizer, a learning rate of 0.001, and categorical cross‑entropy loss.

Training proceeds on a multi‑GPU node equipped with eight RTX 3080 cards, each offering 24 GB of VRAM. I distribute the batch size across the GPUs, achieving a total batch size of 256. The training loop runs for 48 hours, logging each epoch’s loss and accuracy to MLflow. Checkpoint files are saved every 5 epochs, and the best model—measured by validation accuracy—reaches 92.3 % on the held‑out set.

Version control is handled through Git, with data versioning managed by DVC. Each experiment is tagged with a unique run ID, allowing me to reproduce results exactly. The trained model, along with its configuration file, is packaged into a Docker image using a Dockerfile that installs TensorFlow 2.13, CUDA 12.2, and the required dependencies.

Deployment is automated via a CI/CD pipeline on GitHub Actions. On each push, the pipeline builds the Docker image, pushes it to Amazon ECR, and triggers a rolling update on a Kubernetes cluster running on AWS EC2 instances with 32 GB RAM each. The service exposes a REST endpoint that returns predictions in under 150 ms for a single image.

Monitoring is performed with Prometheus and Grafana. I track request latency, error rates, and GPU utilization. Alerts fire if latency exceeds 200 ms or if GPU memory usage stays above 90 % for more than 10 minutes, prompting a scaling event or a model refresh.

A concrete limitation I accept is the high hardware cost: the eight‑GPU node requires a capital outlay of roughly $45,000 and ongoing electricity expenses. This trade‑off between performance and accessibility means the solution is best suited for teams with substantial compute budgets, while smaller projects may need to rely on cloud‑based training services that incur per‑hour fees.
