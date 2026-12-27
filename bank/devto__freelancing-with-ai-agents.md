# Freelancing with AI agents

# Freelancing with AI Agents

I started integrating an AI agent into my freelance workflow a few years ago, and the results have been consistently useful. Below is a practical, step‑by‑step outline of how I structure the work, the tools I rely on, and the numbers that keep the business sustainable.

## Choosing the Right Agent

1. **Define the core task** – I write a one‑sentence description of the deliverable (e.g., “draft a 1,200‑word blog post on renewable energy”).  
2. **Select a model** – I use the OpenAI GPT‑4 API because it balances quality and cost. The price is roughly $0.12 per 1,000 tokens, which translates to about $15 for a typical post.  
3. **Build the prompt** – I create a prompt template that includes context, style guidelines, and a clear output format. For example:  
   ```
   You are a professional writer. Write a 1,200‑word blog post about renewable energy. Use a conversational tone, include two statistics, and end with a call‑to‑action.
   ```  
4. **Test and iterate** – I run five sample outputs, evaluate coherence and factual accuracy, then adjust temperature (0.7) and max tokens (1500) until the results meet my quality bar.

## Automation and Workflow

- **LangChain** orchestrates the prompt, API calls, and post‑processing.  
- **Python 3.11** scripts handle the API requests and store results in a **Google Sheet** for tracking.  
- **Zapier** connects the Google Sheet to **Stripe** for automatic invoicing when a row is marked “Complete”.  
- **GitHub Actions** runs a nightly linting step to ensure the script stays compatible with API version updates.

## Pricing and Time Management

- I charge **$30 per hour** for the overall freelance service, which includes prompt engineering, AI execution, and client review.  
- A typical project (e.g., a 1,200‑word article) takes **4–5 hours** from start to final delivery, resulting in a **$150–$165** fee.  
- The AI reduces the drafting time by roughly **60 %**, allowing me to take on more clients without sacrificing quality.

## Concrete Steps I Follow

1. **Client brief** – I capture requirements in a shared Google Doc.  
2. **Prompt creation** – I translate the brief into the template described above.  
3. **Run the agent** – The Python script sends the prompt to the GPT‑4 API and writes the raw output to a file.  
4. **Review** – I read through the output, verify facts, and edit for tone. This step usually takes **30–45 minutes**.  
5. **Polish and deliver** – I format the final document in **Google Docs** and share the link with the client.  
6. **Invoice** – Zapier detects the “Complete” status in the Google Sheet and generates a Stripe invoice automatically.

## Tools and Numbers at a Glance

| Tool | Purpose | Approx. Cost |
|------|---------|--------------|
| OpenAI GPT‑4 API | Text generation | $0.12 per 1,000 tokens |
| LangChain | Prompt orchestration | Free (open source) |
| Python 3.11 | Scripting | Free |
| Google Sheets | Data storage | Free (personal plan) |
| Zapier | Workflow automation | $20/month |
| Stripe | Payment processing | 2.9 % + $0.30 per transaction |
| GitHub Actions | CI/CD for scripts | Free
