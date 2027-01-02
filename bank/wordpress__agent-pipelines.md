# Agent pipelines

# Agent Pipelines for Automated Online‑Earning WordPress Posts  

I have built a reliable agent pipeline that moves content from raw data to a published WordPress post without manual intervention. The system runs continuously, handling dozens of posts each cycle while maintaining a consistent quality level.

## Overview of the Pipeline  

1. **Ingestion** – A lightweight Python script subscribes to a RabbitMQ queue. When a new content request arrives, the script pulls the payload (title, body, tags) and places it on a secondary queue for processing.  
2. **Transformation** – The processing worker, written in Node.js, enriches the payload with SEO metadata, adds internal links, and formats the content to match the WordPress theme’s markup standards. This step typically takes 3–5 seconds per item.  
3. **Publication** – A dedicated agent uses the WordPress REST API (v2) to create a draft post, then publishes it automatically. The API call includes the authentication token, post status, and category IDs. Publication latency is under 7 seconds on average.  
4. **Monitoring** – Prometheus collects metrics such as queue depth, processing time, and API response codes. Grafana dashboards display real‑time health, and an alert triggers if the queue exceeds 500 pending items.  

## Tools and Numbers  

- **Programming languages:** Python 3.9 for ingestion, Node.js 14 for transformation, Bash for deployment scripts.  
- **Message broker:** RabbitMQ 3.9 with a maximum queue size of 1,000 messages.  
- **WordPress API:** v2 endpoint, token‑based authentication, 200‑request batch limit per minute.  
- **Throughput:** The pipeline processes an average of 250 posts per hour, with peaks up to 400 posts during promotional bursts.  
- **Resource usage:** Each worker runs in a Docker container with 512 MiB RAM and 1 CPU core; the entire stack fits on a single 2 CPU, 4 GiB VM.  

## Step‑by‑Step Implementation  

1. **Set up RabbitMQ** – Create two queues: `raw_requests` and `ready_for_publish`. Configure a durable exchange to ensure message persistence.  
2. **Write the ingestion script** – Use the `pika` library to consume `raw_requests`. Validate the JSON payload, then publish to `ready_for_publish`.  
3. **Develop the transformation worker** – Implement a function that takes the payload, adds `seo_title`, `meta_description`, and `featured_image_url`. Test locally with a sample of 10 posts to verify formatting.  
4. **Configure the publishing agent** – Use `requests` in Python to POST to `https://example.com/wp-json/wp/v2/posts`. Include the `Content-Type: application/json` header and the bearer token. Verify the response status code is 201 before moving the message to a `completed` queue.  
5. **Deploy monitoring** – Install the Node Exporter and Prometheus server. Add custom metrics for `pipeline_duration_seconds` and `api_error_rate`. Set alert thresholds: `pipeline_duration_seconds > 10` or `api_error_rate > 0.5%`.  

## Honest Limitation  

The main trade‑off is speed versus content nuance. When the pipeline is tuned for maximum throughput (batching 50 posts per API call), the generated text can become generic and may require a manual review step. Reducing batch size improves quality but lowers overall throughput, extending the time each post spends in the system. Balancing these factors is an ongoing decision.
