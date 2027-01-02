# Freelancing with AI agents

# Freelancing with AI Agents

I have built a freelance practice around AI agents, turning raw language models into reliable tools that I can sell to clients. The work feels like a blend of traditional consulting and software engineering, and the core process stays the same no matter how the market shifts.

## Choosing the Model and API  

I start by picking a model that balances capability and cost. GPT‑4 via the OpenAI API gives strong reasoning and a generous token window, while Claude from Anthropic offers a more conservative style that some legal clients prefer. I compare price per 1,000 tokens (for example, $0.03 for GPT‑4‑32k versus $0.02 for Claude‑2) and decide which fits the typical project budget. For most tasks I stay within a $200 monthly API spend, which translates to roughly 6 million tokens.

## Building the Agent Pipeline  

The heart of my service is a LangChain‑based pipeline. I create a prompt template that includes:

- A clear role description (e.g., “You are a senior technical writer”).  
- Contextual instructions (e.g., “Use bullet points, keep each section under 150 words”).  
- A list of allowed tools (e.g., “You may call a markdown generator or a data‑lookup function”).  

I then wrap the model call in a simple Python script that:

1. Receives the client brief as JSON.  
2. Formats the prompt with the brief’s key points.  
3. Sends the request to the API with a temperature of 0.2 for deterministic output.  
4. Returns the raw text, which I feed into a post‑processing step that strips out any stray tokens and formats the result in the client’s preferred style (Markdown, Google Docs, or PDF).

To automate the handoff, I connect the script to a Notion workspace via its API. The agent writes a draft directly into a designated page, and I receive a notification in Slack. This reduces manual copy‑pasting and cuts the turnaround time to under two hours for a 2,000‑word deliverable.

## Pricing and Delivery Cadence  

My standard rate is $55 per hour of client‑facing work, which includes prompt design, agent supervision, and final polishing. A typical project (e.g., a 5‑page technical guide) requires about 12 hours of active supervision, so the total fee lands around $660. I usually deliver three such guides per week, which gives me a steady income stream without overcommitting.

## Limitations and Trade‑offs  

The most honest limitation I have encountered is the need for continuous human verification. Even with a low temperature setting, the agent can hallucinate facts or produce off‑tone language that a client would reject. To mitigate this, I allocate roughly 30 % of the project time to manual review and editing. This trade‑off slows the overall delivery schedule but protects my reputation for accuracy.

## Concrete Steps for a New Client  

1. **Clarify Scope** – Ask the client for a brief outline of the desired outcome, length, and any style guides.  
2. **Design Prompt** – Draft a prompt that encodes the role, constraints, and any required tools. Test it with a few sample inputs to ensure consistency.  
3. **Set Up the Agent** – Deploy the LangChain script on a low‑cost VM (e.g., a $5‑per‑month DigitalOcean droplet). Store API keys in environment variables and enable logging.  
4. **Run a Pilot** – Execute the agent on a small, low‑risk portion of the work (e.g., a 500‑
