# Freelancing with AI agents

# Freelancing with AI Agents

I have been offering AI‑driven services on platforms like Upwork and Toptal, building a steady stream of projects that rely on autonomous agents.  

My typical workflow starts with a clear client brief captured in a Notion page. I create a prompt template in a Google Doc, then load it into a LangChain chain that calls the OpenAI GPT‑4 API. I set the token limit to 1024 and use a temperature of 0.7 to balance creativity and reliability.  

For data‑heavy tasks, I connect the agent to a Pinecone vector store via a Python script. The script pulls relevant embeddings, runs the agent’s reasoning loop, and returns concise answers. I run the script inside a Docker container on a Linode 4GB instance, which costs about $10 per month.  

I charge $75 per hour for the design and integration phase, and $120 per hour for the delivery and iteration phase. A recent project that automated a lead‑scoring pipeline took 12 hours of agent time and 4 hours of my oversight, resulting in a total invoice of $1,680.  

The main limitation I have encountered is that AI agents can produce hallucinated data, especially when reasoning over niche domain terminology. This forces me to allocate additional time for manual verification, which reduces overall speed and adds a quality‑control step that the client must budget for.  

Tools I rely on daily include:  

- OpenAI GPT‑4 API (paid per token)  
- LangChain for orchestration  
- Pinecone for vector storage  
- Docker for environment consistency  
- GitHub Actions for automated testing  
- Stripe for invoicing  

By keeping the agent’s scope narrow, using deterministic prompts, and budgeting extra time for verification, I maintain reliable delivery while offering AI‑augmented freelance services.
