# Freelancing with AI agents

# Freelancing with AI Agents: A Practitioner’s Playbook

I have built a freelance practice around creating and deploying AI agents for clients who need automation, content generation, or decision support. Below is the exact workflow I follow, the tools I use, the pricing structure I’ve settled on, and the single limitation that shapes every project.

## 1. Define a Precise Service Niche  
I focus on three core offerings:  
- **Custom chat assistants** that integrate with a client’s website or Slack workspace.  
- **Data‑driven report generators** that pull from spreadsheets or APIs and output PDFs or markdown.  
- **Workflow automators** that chain together multiple AI calls (e.g., extract → summarize → approve).  

Choosing a narrow niche lets me speak directly to a client’s pain point and reduces the back‑and‑forth on scope.

## 2. Build a Minimal Viable Product (MVP)  
1. **Framework** – I start with LangChain because it provides ready‑made connectors for OpenAI’s GPT‑4 API, vector stores, and chain construction.  
2. **Language** – Python 3.11 with the `openai` client library (version 1.28).  
3. **Prompt Library** – I keep a `prompts/` folder in the repo, each prompt stored as a separate `.yaml` file for easy versioning.  
4. **Testing** – I use `pytest` with a small suite of unit tests that verify the agent returns the expected JSON schema for at least three sample inputs.  

The MVP typically takes me 12–16 hours to get a functional prototype running locally.

## 3. Create a Concrete Portfolio  
- **GitHub Repository** – I maintain a public repo named `ai‑agent‑templates`. Inside, each service has its own folder containing:  
  - `README.md` with a one‑sentence description, a screenshot of the UI (if applicable), and a “Results” section that lists measurable outcomes (e.g., “Reduced manual data entry by 30 %”).  
  - `requirements.txt` with pinned versions (`openai==1.28.0`, `langchain==0.0.312`).  
- **Demo Video** – I record a 2‑minute screen capture (using OBS) that walks through the agent’s input, output, and any custom configuration. I host the video on a private YouTube link and embed it in the README.  

Having a live repo and demo video gives clients immediate proof of capability without needing a lengthy explanation.

## 4. Set a Transparent Pricing Model  
I price by the hour for the design and implementation phase, then switch to a fixed‑price model for delivery.  

- **Hourly Rate:** $45 per hour (covers my time for prompt engineering, testing, and client communication).  
- **Estimated Effort:** I break the project into tasks (e.g., “build agent skeleton – 4 h”, “integrate with Slack API – 6 h”, “write documentation – 2 h”). Summing these gives a total estimate; I add a 10 % buffer for unexpected tweaks.  
- **Fixed‑Price Example:** For a report generator that expects 25 hours of work, I quote $1,200 (25 h × $45 + 10 % buffer).  

Clients appreciate the clarity; they can see exactly how the price is derived.

## 5. Outreach and Client Acquisition  
- **LinkedIn** – I publish a short post (150–
