# AI workflows

# Building Reliable AI Workflows

I design AI workflows that move data from raw files to production models. The process is iterative, reproducible, and grounded in concrete tools and numbers.

**1. Data acquisition**  
I pull images from a public API and store them in a folder hierarchy organized by class. Each class folder contains roughly 500 images, giving a total dataset size of about 10,000 images.

**2. Annotation**  
I use Label Studio to annotate the images. The labeling phase consumes about 2 hours per 1,000 images, and I end up with 10,000 labeled examples.

**3. Preprocessing**  
I run a Python script that uses OpenCV to resize each image to 256×256 pixels, convert to grayscale, and normalize pixel values to the range [0, 1]. The script processes 1,000 images in under 5 minutes on a standard laptop CPU.

**4. Model training**  
I employ PyTorch with a ResNet‑50 backbone. Training runs for 30 epochs, batch size 32, and a learning rate of 0.001. Each epoch completes in approximately 12 minutes on a single NVIDIA RTX 3080 GPU.

**5. Validation**  
I hold out 20% of the data (2,000 images) for validation. After training, the model achieves an accuracy of 87% on this set, with a precision of 0.89 and recall of 0.86.

**6. Export and containerization**  
I export the trained PyTorch model to ONNX format, then create a Docker image that includes the ONNX Runtime and the model file. The image size is about 250 MB.

**7. Deployment**  
I deploy the container on a server running NVIDIA Triton Inference Server. The server listens on port 8000 and can serve up to 50 concurrent requests. I monitor average inference latency, which stays below 80 ms for a batch of 4 images.

**8. Monitoring and alerts**  
I instrument the system with Prometheus, collecting metrics on request count, latency, and error rate. Alerts trigger if latency exceeds 100 ms or if the error rate rises above 2%.

**Limitation**  
The main trade‑off is the need for regular retraining; the compute budget required for each training run consumes significant GPU time, which can delay updates when new data becomes available.
