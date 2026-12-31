# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, and here's how I structure my work.

**Defining the service**  
I offer automated content creation for small businesses, delivering blog posts, newsletters, and product descriptions on demand.

**Choosing the framework**  
I use LangChain to orchestrate the agents, with GPT‑4 as the language model, and I connect to Zapier for API integration. The core pipeline consists of three agents: a summarizer, a writer, and a reviewer.

**Step‑by‑step workflow**  
1. I receive a brief from the client through a Google Form.  
2. The summarizer agent extracts key points and stores them in a JSON file in my GitHub repository.  
3. The writer agent consumes the JSON, generates a draft using the prompt I authored, and saves the draft as a Markdown file.  
4. The reviewer agent checks the draft against a style checklist and returns a score; if the score is below 80, the writer rewrites the section.  
5. I merge the final Markdown into the client’s CMS via a Zapier webhook.  

**Tools and numbers**  
- Development environment: VS Code, GitHub, GitHub Actions for CI.  
- Deployment: AWS Lambda (Python 3.11) with a 15 second timeout.  
- Pricing model: $45 per hour, or a flat fee of $300 for a 1500‑word article, which averages 6.7 hours of work.  
- Volume: I complete roughly 30 engagements per cycle, delivering more than 50,000 words of content.  

**One honest limitation**  
The main trade‑off is the upfront time required for prompt engineering; refining the prompts can take several hours before the agents produce reliable output, and each additional API call adds to the overall cost.  

By keeping the process modular, tracking concrete metrics, and being transparent about the cost‑vs‑effort balance, I have been able to sustain a reliable freelance business using AI agents.
