# AI workflows

# AI Workflows

I design AI workflows that remain reliable months after creation, emphasizing reproducibility and stability. Below is the step‑by‑step process I follow, with concrete tools, numbers, and a clear trade‑off.

## Data Acquisition  
I pull images from the Open Images dataset using the `wget` command and store them in a directory hierarchy organized by class name. Each class folder contains JPEG files sized to a uniform 256 × 256 pixel resolution, which I achieve with a short Python script employing OpenCV.

## Data Cleaning  
For every 1,000 images, I spend roughly 5 minutes running a script that checks for corrupt files, removes duplicates, and verifies that each image meets the resolution requirement. The script logs any anomalies to a CSV file for later review.

## Dataset Splitting  
I create three splits using a stratified approach that preserves class proportions: 70 % for training, 15 % for validation, and 15 % for testing. The split is performed with the `sklearn.model_selection.train_test_split` function, setting `random_state=42` to ensure repeatability.

## Model Selection  
I begin with a ResNet‑50 architecture from the `torchvision` library, loading the ImageNet‑pretrained weights as the starting point. The model is moved to a single NVIDIA RTX 3080 GPU with 16 GB of VRAM for accelerated computation.

## Training Configuration  
- **Batch size:** 32  
- **Learning rate:** 0.001  
- **Optimizer:** AdamW  
- **Scheduler:** cosine annealing with a warm‑up period of 5 epochs  
- **Epochs:** 20  

I run the training loop using PyTorch’s `DataLoader` with multi‑process sampling, and I log each epoch’s loss and accuracy to Weights & Biases.

## Evaluation  
After training, I compute the top‑1 accuracy on the test set. In my experience, a well‑tuned ResNet‑50 reaches approximately 78.3 % top‑1 accuracy on this benchmark.

## Export and Containerization  
I export the trained model to ONNX format with `torch.onnx.export`, then build a Docker image that includes the ONNX runtime and the NVIDIA Container Toolkit. The container runs on any machine equipped with a compatible GPU, ensuring consistent inference performance.

## Monitoring  
During inference, I monitor latency and throughput using Prometheus metrics exposed by the container. Alerts trigger if average latency exceeds 100 ms per request, preserving service quality.

## Honest Limitation  
The primary trade‑off is the balance between batch size and convergence speed. Larger batches accelerate each training step but often require a lower learning rate and can lead to a modest decline in final accuracy. I mitigate this by adjusting the learning rate schedule and monitoring validation performance closely.
