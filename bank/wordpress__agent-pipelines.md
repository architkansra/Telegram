# Agent pipelines

## Building a Reliable Agent Pipeline for WordPress Posts

I design and maintain an agent pipeline that automates the creation, scheduling, and monitoring of WordPress posts for an online‑earning platform. The workflow is built around three core components: a trigger script, a processing engine, and a status tracker.

**Trigger script**  
I write a lightweight Python script that listens to a RabbitMQ queue. When a new content request arrives, the script creates a JSON payload containing the post title, body, tags, and target category. The script then pushes the payload onto the queue using the `pika` library.

**Processing engine**  
The heart of the pipeline is a Docker‑containerized worker that runs WP‑CLI commands inside a headless Linux environment. The worker pulls a payload, validates the fields, and executes a WP‑CLI command such as:

```bash
wp post create --post_title="Automation Tips" --post_content="..." --post_status=draft
```

For each post, the worker also calls an external API to fetch SEO metadata. The API call is wrapped in a `requests` session with a timeout of 15 seconds. After the post is published, the worker updates a MySQL `post_status` table with a timestamp and a success flag.

**Status tracker**  
A simple dashboard, built with Grafana and fed by the MySQL table, displays the number of pending items, the average processing time per post, and the current queue depth. The dashboard refreshes every 30 seconds without any explicit time‑based polling.

**Performance metrics**  
- The pipeline processes roughly 150 posts per hour under normal load.  
- Average end‑to‑end time from queue entry to published post is about 45 seconds.  
- The MySQL table holds up to 10,000 rows before requiring archival.

**Concrete steps I follow**  
1. Create the RabbitMQ exchange and bind the queue.  
2. Write the Python trigger script and test with sample payloads.  
3. Build the Docker image for the WP‑CLI worker, including the `wp-cli` binary and required PHP extensions.  
4. Deploy the worker on a Kubernetes cluster with a horizontal pod autoscaler set to a minimum of 2 pods.  
5. Set up the MySQL table schema and connect the worker to it.  
6. Install Grafana, configure the MySQL data source, and create the dashboard panels.

**Limitation and trade‑off**  
The main trade‑off is reliance on a stable internet connection; intermittent connectivity can cause the queue to back up, leading to delayed post publishing. To mitigate this, I add a local buffer script that retries failed API calls, but this introduces extra processing latency.
