# AI workflows

# My AI Workflow for Reliable, Repeatable Projects

I start every AI project by defining a clear objective and listing the concrete outputs I need. The first step is to gather data that directly reflects the problem I am solving. I typically collect between 5,000 and 20,000 labeled examples, storing them in a version‑controlled repository using **Git**. Each dataset is organized in a folder structure that separates raw files, processed versions, and metadata.

Next, I move the data into a **Jupyter Notebook** environment where I perform preprocessing. I normalize numerical features to a mean of 0 and a standard deviation of 1, and I convert categorical variables with one‑hot encoding. I allocate about 80 % of my time to this stage because clean, well‑structured data consistently improves model performance. I use **Pandas** for tabular manipulation and **OpenCV** for image processing when needed.

Once the data is ready, I select a baseline model. For tabular data I often start with a **scikit‑learn** Gradient Boosting classifier, while for image tasks I employ a pre‑trained **TensorFlow** or **PyTorch** model and fine‑tune it on my dataset. I set a batch size of 32 and a learning rate of 0.001, then train for 50 epochs, monitoring validation loss with early stopping patience of 5. These hyperparameters have proven stable across many projects.

After training, I evaluate the model using metrics that match the business goal: accuracy, F1‑score, or mean absolute error, depending on the problem. I keep a log of each experiment in a **MLflow** tracking server, noting the exact software versions, random seeds, and hardware specifications (e.g., a single NVIDIA RTX 3080 GPU). This practice lets me reproduce results months later without guesswork.

Deployment follows evaluation. I containerize the trained model with **Docker**, creating an image that includes the model file, required libraries, and a simple API built with **FastAPI**. The container runs on a modest cloud VM, handling up to 100 requests per second with latency under 150 ms. I set up automated tests that verify the API returns expected shapes and that the model’s predictions stay within a predefined confidence interval.

Throughout the workflow I maintain a habit of documenting every decision in a markdown file inside the repository. This habit ensures that anyone — including future me — can understand the rationale behind data choices, model tweaks, and deployment settings.

### One honest limitation

The main trade‑off I face is compute cost versus model performance. Fine‑tuning large pre‑trained models on custom data often requires more GPU hours than using a ready‑made API, which can increase operational expenses. I mitigate this by using mixed‑precision training and by selecting the smallest model that meets accuracy thresholds, but the balance always demands careful monitoring.
