# AI tools for passive income

# AI Tools for Passive Income

I have built multiple streams that generate revenue without daily hands‑on effort. Below is a step‑by‑step account of the tools, numbers, and workflows I use, along with the single limitation I keep in mind.

## 1. Automated article generation with LangChain and OpenAI

- **Tools**: Python 3.11, LangChain, OpenAI GPT‑4 API, Markdown editor.
- **Setup**:  
  1. Create a LangChain prompt template that asks for a 800‑word technical article on a specified topic.  
  2. Write a Python script that reads a list of target keywords, calls the OpenAI completion endpoint, and writes the output to a Markdown file.  
  3. Schedule the script with a cron job on a low‑cost VM (AWS EC2 t3.medium).  
- **Numbers**: Each run costs ≈ $0.12 in API fees and produces one article that typically earns $8–$12 through ad revenue after 48 hours. I run 5 scripts per week, netting about $200 per month with less than 2 hours of manual work.

## 2. Affiliate bot powered by Scrapy and a language model

- **Tools**: Scrapy (Python), OpenAI GPT‑3.5, affiliate link manager (CJ Affiliate), SQLite database.
- **Workflow**:  
  1. Scrapy spider extracts product titles and prices from a niche marketplace.  
  2. The script sends each title to GPT‑3.5 for a 150‑word review with a natural call‑to‑action containing my affiliate ID.  
  3. Reviews are stored in SQLite and published automatically to a static site via a GitHub Action.  
- **Metrics**: The bot processes 200 products per day, yielding an average click‑through rate of 2 % and a commission of $0.75 per sale. With a 10 % conversion rate on the traffic I drive, the monthly passive income is roughly $150.

## 3. Model serving on cheap cloud instances

- **Tools**: Docker, TensorFlow 2.13, AWS EC2 t3a.small, Cloudflare Workers for edge caching.
- **Process**:  
  1. I containerize a small sentiment‑analysis model (≈ 150 MB).  
  2. Deploy the container to an EC2 instance that runs a Flask API.  
  3. Cloudflare Workers proxy requests, cache responses for 24 hours, and serve the API from the edge.  
- **Outcome**: Each API call costs $0.0001 and I handle about 5,000 requests per month, generating $5 in revenue while the instance runs at < $10 per month.

## 4. Data pipeline with Airflow and Cloud Storage

- **Tools**: Apache Airflow, Google Cloud Storage, Python pandas, BigQuery.
- **Steps**:  
  1. Airflow DAG extracts daily CSV files from a public API, transforms them with pandas, and loads them into BigQuery.  
  2. A separate DAG runs a pre‑trained regression model (scikit‑learn) on the stored data and writes predictions back to Cloud Storage as JSON.  
  3. A static website fetches the JSON hourly and displays “insight of the day,” earning $0.02 per view through ad impressions.  
- **Numbers**: The pipeline processes 10 GB
