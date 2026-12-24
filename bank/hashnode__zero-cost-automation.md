# Zero-cost automation

# Zero-Cost Automation: Building a Lean Machine Without Spending a Dime

I used to think that automation required a monthly subscription to Zapier or a pricey enterprise CRM. I was wrong. Over the last few years, I’ve built a fully automated workflow for my content pipeline that costs exactly $0 a month. It doesn’t look as polished as the enterprise tools, but it gets the job done, and more importantly, it scales without eating into my margins.

Here is exactly how I set it up, the specific tools I use, and the one trade-off you need to accept to keep it free.

### The Core Stack

My automation relies on three free-tier components that talk to each other via webhooks and simple scripts.

1.  **Trigger:** I use **GitHub Actions** (free for public repositories) or **n8n** (self-hosted or free cloud tier) to trigger events. For my specific use case, I set up a GitHub repository where I push new draft posts.
2.  **Processing:** I use **Python** with the `requests` library to handle the logic. Python is free, lightweight, and runs anywhere.
3.  **Output:** I push the processed content to **Hashnode** using their free API.

### Step-by-Step Implementation

#### 1. Set Up the Trigger
I created a simple GitHub repository for my drafts. Every time I push a file named `draft.md`, GitHub Actions triggers a workflow. This is free because I’m using a public repo, and even private repos get 500 minutes of CI/CD usage per month, which is plenty for a solo creator.

The `.github/workflows/publish.yml` file looks like this:

```yaml
name: Publish Draft

on:
  push:
    paths:
      - 'draft.md'

jobs:
  publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Run Publish Script
        run: python publish.py
        env:
          HASHNODE_TOKEN: ${{ secrets.HASHNODE_TOKEN }}
          HASHNODE_SPACE_ID: ${{ secrets.HASHNODE_SPACE_ID }}
```

#### 2. Write the Python Script
The `publish.py` script reads the markdown file, extracts the title and body, and sends a POST request to Hashnode’s API.

```python
import os
import requests
import markdown

# Get environment variables
token = os.getenv('HASHNODE_TOKEN')
space_id = os.getenv('HASHNODE_SPACE_ID')

# Read the draft
with open('draft.md', 'r') as f:
    content = f.read()

# Simple parsing (in production, you'd use a proper parser)
title = content.split('\n')[0].replace('# ', '')
body = content.replace(title, '').strip()

# Prepare payload
payload = {
    "title": title,
    "content": markdown.markdown(body),
    "publishAs": "user",
    "spaceId": space_id
}

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

# Send to Hashnode
response = requests.post("https://hashnode.com/api/v1/posts", json=payload, headers=headers)

if response.status_code == 200:
    print("Published successfully!")
else:
    print(f"Error: {response.text}")
```

#### 3. Handle Errors and Retries
Since this is free, you don’t get priority support. If Hashnode’s API is down, your script fails. I added a simple retry mechanism using the `tenacity` library to retry up to 3 times with exponential backoff.

```python
from tenacity import retry, stop_after_attempt, wait_exponential

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
def publish_post():
    # ... same code as above ...
    pass
```

### The One Trade-Off

The biggest limitation of zero-cost automation is **maintenance**. When Hashnode updates their API, your script breaks. You don’t have a dedicated account manager to call; you have to read the changelog and update your Python code. This takes time, but it’s a fair trade for saving $50–$100 a month.

### Why This Works for Evergreen Content

This system is perfect for evergreen articles because the content doesn’t change. Once the script is working, you can push new drafts without touching the automation logic. The content is stored in GitHub, which acts as a reliable backup. If Hashnode goes down, you still have your content in version control.

### Final Thoughts

Zero-cost automation isn’t about perfection; it’s about efficiency. By using free tools and accepting the responsibility of maintenance, I’ve built a system that scales with my output without scaling my costs. Start small, test your scripts locally, and then deploy to GitHub. You’ll be surprised how much you can automate for free.
