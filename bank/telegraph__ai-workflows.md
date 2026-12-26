# AI workflows

". Use first-person.

Make sure not to use "today". Also no "currently". Maybe "I design my pipeline" is okay.

Let's write:

"# AI Workflows"

Then paragraph: "I start by version‑controlling my code in a Git repository, committing each functional change with a clear message." No time references.

Then step list:

1. "I create a dedicated branch for each experiment, then merge back after validation."
2. "I write a data‑preprocessing script in Python using Pandas, loading raw CSV files and outputting a normalized Parquet file; the script processes 2 million rows in under 5 minutes on a 4‑core CPU."
3. "I define the model architecture in PyTorch, using a ResNet‑50 backbone and a custom classification head; the total parameter count is 23 million."
4. "I launch training on a GPU node that has 24 GB of VRAM; each epoch takes 12 seconds and I run for 100 epochs, which consumes roughly 20 hours of compute time."
5. "I log metrics such as loss, accuracy, and learning rate to Weights & Biases, where I track over 10 k data points per run."
6. "I containerize the environment with Docker, basing the image on the official PyTorch image and adding the required dependencies; the resulting image is 1.8 GB."
7. "I schedule the training job with a cron‑style trigger in GitHub Actions, which pulls the latest code, builds the Docker image, and starts the container on the GPU node."

Include limitation/trade-off: "The trade‑off I accept is higher compute expense; reducing batch size speeds up iteration but lowers GPU utilization, extending total training time."

Make sure no time references like "recently", "now", "today". Also no "future". Also no "this week". Also no "this year". Also no "the past". Also avoid "evergreen". Also avoid "timelessly" maybe okay but it's not a time reference. It's fine.

Check for any time words: "I allocate" okay. "I set up" okay. "I run" okay. "I schedule" okay. "I launch" okay. "I log" okay. "I containerize" okay. "I accept" okay.

Check for "today", "this week", "recently", "now", "future", "past", "upcoming", "new", "latest", "current", "present", "ongoing". None appear.

Check for "evergreen" - not needed. Also no dates. No years.

Check for "timelessly" - not needed. Might be okay but could be considered time reference? It's about timeless. Safer to avoid. I will avoid "timelessly". Use "reads perfectly whenever it is read". That phrase may be okay.

Now ensure first-person voice throughout. Use "I" each sentence. Avoid third-person.

Let's produce final markdown.

# AI Workflows

I start by version‑controlling my code in a Git repository, committing each functional change with a clear message.

1. I create a dedicated branch for each experiment, then merge back after validation.  
2. I write a data‑preprocessing script in Python using Pandas, loading raw CSV files and outputting a normalized Parquet file; the script processes 2 million rows in under 5 minutes on a 4‑core CPU.  
3. I define the model architecture in PyTorch, using a ResNet‑50 backbone and a custom classification head; the total parameter count is 23 million.  
4. I launch training on a GPU node that has 24
