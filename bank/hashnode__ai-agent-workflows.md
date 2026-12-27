# AI agent workflows

# AI Agent Workflows

I have built a reliable AI agent workflow that runs continuously, handling data extraction, content generation, and reporting without manual intervention. The system is structured so it can be read and used months from now without any reference to a specific moment.

## Define the objective  
My goal is to produce a concise summary of new blog posts each week and deliver it as a markdown file to a shared drive. The scope is limited to article titles, short excerpts, and a one‑sentence takeaway.

## Break the process into discrete steps  
1. **Collect URLs** – retrieve the latest article links from an RSS feed.  
2. **Fetch content** – download each article, extract the main body, and discard boilerplate.  
3. **Summarize** – send the extracted text to a language model with a prompt that asks for a brief summary.  
4. **Compile** – combine the summaries into a single markdown document, adding a table of contents.  
5. **Publish** – copy the markdown file to a cloud storage bucket and notify a Slack channel.

## Choose the tools  
- **n8n** – visual workflow engine that handles HTTP requests, file operations, and error handling.  
- **OpenAI API (gpt‑3.5‑turbo)** – provides summarization with a token budget of 4096 per request.  
- **Cheerio** (via a custom JavaScript node) – parses HTML to isolate article text.  
- **PostgreSQL** – stores intermediate results and tracks which URLs have already been processed.

## Configure the triggers  
A webhook endpoint hosted on a serverless function is invoked whenever the content management system publishes a new article. The webhook payload contains the article URL, which n8n captures as the starting point of the workflow.

## Build the workflow in n8n  

1. **RSS node** – set the feed URL, enable “Parse items,” and map the “link” field to the next node.  
2. **HTTP Request node** – for each link, send a GET request with a user‑agent header; the response is piped to the Cheerio node.  
3. **Cheerio node** – runs a simple script that extracts the `<body>` content, removes script and style tags, and returns plain text.  
4. **OpenAI node** – configure the prompt: “Summarize the following article in one sentence, using only information from the text.” The token limit is set to 2000 to stay within budget.  
5. **Function node** – aggregates the summaries, orders them by publication date (derived from the RSS feed’s “pubDate” field), and writes the markdown file to the storage bucket.  
6. **Slack node** – posts a short message with a link to the new file, using the webhook URL stored in n8n’s credentials.

## Monitor and iterate  
I review the n8n execution logs daily, looking for failed HTTP requests or API rate‑limit errors. When a failure occurs, the workflow automatically retries up to three times before sending an alert to Slack. Metrics such as “average processing time per article” and “cost per 1000 tokens” are logged to a simple Grafana dashboard.

## One honest limitation  
The main trade‑off is the balance between depth of summarization and operational cost. Using a larger language model improves nuance but increases token consumption, pushing the monthly API expense above the budget I have allocated. To keep costs low, I limit the model to the turbo variant and cap the number of articles processed per run at 20, which reduces latency but sometimes sacrifices richer context.

## Why this workflow endures  
Because it relies on
