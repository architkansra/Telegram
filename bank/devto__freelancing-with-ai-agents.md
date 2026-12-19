# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice where AI agents handle the bulk of content creation, research, and client communication. The core of my workflow runs on a Python 3.11 script that calls the OpenAI GPT‑4 API through a LangChain wrapper. I start each project by writing a concise prompt template that defines the tone, structure, and key points the client wants. The template is stored in a Notion page, and I version‑control it with Git.

To automate the hand‑off, I use a GitHub Actions pipeline that triggers when a new task card appears in my Notion board. The pipeline pulls the prompt, runs the script, and writes the output to a Google Doc that I share with the client via a Stripe invoice link. Payments are processed through Stripe, and I charge $45 for a 500‑word article, $120 for a 2,000‑word report, and $200 for a custom SEO audit. In a typical month I deliver eight articles, two reports, and one audit, netting roughly $1,200 in revenue while spending about five hours on prompt refinement and three hours on client follow‑up.

My tool stack includes:
- **LangChain** for chaining prompts and external data sources  
- **OpenAI GPT‑4** for text generation  
- **Python 3.11** with the requests library for API calls  
- **GitHub Actions** for scheduled runs  
- **Notion** for task tracking and prompt storage  
- **Zapier** to forward client emails into the task queue  
- **Stripe** for invoicing and payment collection  

A concrete example: a client requested a 1,500‑word blog post on sustainable building practices. I fed the prompt into the script, which retrieved relevant statistics from a public PDF via a custom scraper, generated the article in 12 minutes, and posted the draft to the shared Google Doc. The client approved the draft after a 30‑minute review, and I sent the final version with a Stripe link. The entire cycle took under an hour from request to delivery.

The main limitation I have encountered is the upfront time required to design robust prompt templates. Crafting a prompt that consistently produces high‑quality output can take several hours, and if the template is too generic the agent may miss nuanced client requirements, leading to revisions. This trade‑off means I must invest time before the first deliverable, but once the template is solid, subsequent work flows smoothly.
