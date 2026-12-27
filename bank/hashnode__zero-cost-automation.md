# Zero-cost automation

# Zero‑Cost Automation

I write code that runs without paying for services. The entire workflow lives on tools that are free to use and on hardware I already own.

## Set up the environment
I install Docker on my laptop and pull the n8n community image. The container starts automatically when the machine boots, so the automation is always ready.

## Create a simple workflow
Inside n8n I add a "Cron" node set to “every hour”. The node calls a webhook that triggers a Python script stored in a GitHub repository. The script reads a CSV file from a public bucket, processes the rows, and writes the results back to the same bucket.

## Automate the script execution
I add a GitHub Action file that runs the Python script when the repository receives a push event. The Action is configured to run on the `main` branch without any time‑based schedule, so it fires only when I make a change.

## Connect the pieces
The webhook URL is added as an environment variable in the n8n Docker container. When the Cron node fires, it sends a POST request to that URL, which starts the script. The script finishes in under a second for typical data sizes, and the response is logged in the n8n console.

## Monitor without cost
I enable n8n’s built‑in logs and forward them to a free Google Drive folder using a simple “Webhook” node. The logs show each execution, the number of rows processed, and any errors.

## One honest limitation
The trade‑off is that the automation relies on my laptop staying powered on and connected to the internet. If the machine is shut down, the Cron node cannot fire, and the workflow pauses until the device is back online. This means I must manage electricity usage and ensure a stable network connection, which is a modest ongoing cost.
