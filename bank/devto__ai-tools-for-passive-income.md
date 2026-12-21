# AI tools for passive income

# Building Passive Income with AI APIs: A Step‑by‑Step Guide

I started by selecting a niche that could be expressed as a short prompt and monetized through a simple API. The goal was to create a system that required minimal ongoing effort after the initial setup.

## 1. Choose a Prompt‑Driven Service  
I focused on generating custom text responses (e.g., marketing copy, short story outlines, code snippets). The service needed to accept a few input parameters and return a polished output.

## 2. Build a Prompt Library  
I used Notion to organize over 150 prompt templates. Each template was stored as a JSON object with placeholders for variables such as `topic`, `tone`, and `length`. I exported the library to a `prompts.json` file and version‑controlled it with Git.

## 3. Wrap the Prompt with an API Layer  
I wrote a lightweight Flask app that:
- Loads the prompt library at startup.
- Accepts a POST request with a JSON payload containing the variable values.
- Selects the appropriate template, fills the placeholders, and forwards the completed prompt to the OpenAI API.
- Returns the model’s response as JSON.

The code runs in a Docker container based on the `python:3.11-slim` image. I set the container’s memory limit to 256 MiB, which keeps the monthly cloud cost at roughly $5 on a DigitalOcean droplet.

## 4. Deploy as a Serverless Function  
To avoid managing a always‑on server, I migrated the Flask app to AWS Lambda using Zappa. The deployment pipeline is triggered by a GitHub Actions workflow that:
1. Builds the Docker image.
2. Packages it for Lambda.
3. Updates the function configuration.

The Lambda timeout is set to 30 seconds, which is sufficient for the typical request latency of 2–4 seconds from the OpenAI API.

## 5. Integrate Payment Processing  
I added Stripe Checkout to the front end. When a user submits a request, the front‑end calls my API, receives a temporary payment link, completes the payment, and then the API processes the request. Each API call costs $0.02 on the OpenAI pay‑as‑you‑go plan, and I price the service at $0.10 per request, yielding a 5× margin.

## 6. Automate Marketing  
I created a Twitter bot that posts a new prompt example every day, linking to a free trial. The bot runs on a Cloudflare Worker and uses the same Stripe webhook to track conversions. Over a three‑month period, the trial‑to‑paid conversion rate stabilized at about 8 %.

## 7. Monitor and Iterate  
I set up Prometheus to scrape Lambda metrics and Grafana dashboards to visualize request volume, error rate, and revenue. When the error rate exceeds 0.5 %, I receive a Slack alert and investigate the offending logs.

## Honest Limitation  
The primary trade‑off is the upfront development time. Building the prompt library, testing the API, and integrating payment required several weeks of work before any revenue began to flow. Once live, the system runs with less than 1 hour of weekly maintenance.

## Tools & Numbers Summary  
- **Prompt library**: Notion → JSON → Git (150 templates)  
- **API framework**: Flask (Python) in Docker (256 MiB)  
- **Deployment**: AWS Lambda via Zappa, GitHub Actions CI/CD  
- **AI model**: OpenAI GPT‑3.5, $0.02 per request  
- **Pricing**: $0.10 per request
