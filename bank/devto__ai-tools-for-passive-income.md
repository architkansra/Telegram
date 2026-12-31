# AI tools for passive income

# AI Tools for Passive Income

I have built several streams that generate money without daily hands‑on work. Below is a step‑by‑step account of the tools, numbers, and processes I use, plus a candid limitation that shapes the trade‑off.

## 1. Content Generation with GPT‑4

- **Tool**: OpenAI API (GPT‑4 model) accessed via the official Python client.
- **Setup**:  
  1. Create an API key in the OpenAI dashboard.  
  2. Install the client: `pip install openai`.  
  3. Write a small script that reads a list of target keywords and sends a prompt with a temperature of 0.7.
- **Numbers**:  
  - Cost: $0.0008 per 1,000 tokens (approximately $0.02 per 2,500 words).  
  - Output: 5,000 words per month, costing roughly $4.
- **Process**:  
  1. Define a keyword list (e.g., “budget travel tips”).  
  2. Run the script nightly; it writes each article to a markdown file in a Hugo static site repository.

## 2. Automated Blog Publishing

- **Tool**: Hugo static site generator + GitHub Actions.
- **Setup**:  
  1. Install Hugo (`brew install hugo` or download the binary).  
  2. Create a new Hugo site: `hugo new site income-blog`.  
  3. Add a GitHub Action workflow that commits the generated markdown files and triggers a build on the `main` branch.
- **Numbers**:  
  - Build time: ~30 seconds per run.  
  - Deploy cost: free on GitHub Pages.
- **Process**:  
  1. The nightly script runs the Hugo command (`hugo -s .`) to generate HTML.  
  2. GitHub Actions push the `public` folder to the `gh-pages` branch, updating the live site automatically.

## 3. Affiliate Site with AI‑Curated Reviews

- **Tool**: LangChain + Pinecone vector database + Zapier.
- **Setup**:  
  1. Install LangChain: `pip install langchain`.  
  2. Create a Pinecone index (free tier allows up to 1 GB).  
  3. Write a chain that pulls product specs from a public API (e.g., Amazon Product Advertising API) and stores embeddings in Pinecone.
- **Numbers**:  
  - API calls: 200 per month, costing about $0.10.  
  - Vector storage: 500 KB, well within the free tier.
- **Process**:  
  1. The chain generates a 300‑word review for each product, embeds it, and stores it.  
  2. Zapier monitors the Pinecone index; when a new vector appears, it creates a draft post on a WordPress site with the affiliate link embedded.

## 4. Digital Product Marketplace

- **Tool**: Midjourney (image generation) + Gumroad (sales platform).
- **Setup**:  
  1. Subscribe to Midjourney (basic plan costs $10 per month).  
  2. Use the `/imagine` command to generate 10 unique ebook covers per week.  
  3. Upload the PDFs and images to Gumroad, set a price of $7.
- **Numbers**:  
  - Production cost: $0 (image generation).  
  - Platform fee
