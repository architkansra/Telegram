# Freelancing with AI agents

# How I Built a Self-Running Freelance Business Using AI Agents

When I first started freelancing, I was trading hours for dollars. If I wasn’t typing, I wasn’t earning. That ceiling felt insurmountable until I stopped thinking of AI as a tool I *used* and started treating it as a team I *managed*.

Today, I don’t just write copy or code; I build systems where AI agents handle the heavy lifting, and I handle the strategy and quality control. It’s not about replacing the freelancer; it’s about scaling the freelancer.

Here is exactly how I structured my workflow using autonomous AI agents, the specific tools I rely on, and the one trade-off that keeps me honest.

## The Mindset Shift: From Tool to Team

Most people use AI like a fancy search engine or a spellchecker. I use it like an employee.

An "AI agent" in this context isn’t just a chat window. It’s a system that can:
1.  **Perceive** a task (e.g., "Find leads for this client").
2.  **Plan** the steps needed.
3.  **Act** by using tools (browsing the web, writing code, sending emails).
4.  **Reflect** on the outcome and adjust.

My job shifted from doing the work to defining the prompt, setting the constraints, and reviewing the output.

## The Stack: Tools That Actually Work

You don’t need a complex tech stack to start. You need reliability. Here is the core stack I use to run my freelance business:

### 1. The Orchestrator: Make.com or Zapier
I use **Make.com** as the central nervous system. It connects different AI models and services. When a client sends a request, Make.com triggers the workflow. It’s visual, reliable, and handles the "if this, then that" logic better than raw API calls for most freelancers.

### 2. The Brain: Claude 3.5 Sonnet or GPT-4o
For complex reasoning, I use **Claude 3.5 Sonnet**. It handles long contexts better and writes more natural, less "AI-sounding" copy. For coding tasks, I switch to **GPT-4o** because its code generation is slightly more robust for quick prototypes. I don’t use both for the same task; I pick the right tool for the job.

### 3. The Hands: Custom Scripts via API
I don’t just copy-paste. I write simple Python scripts that call the AI APIs. This allows me to:
*   Process 100 leads at once.
*   Format data into CSVs automatically.
*   Schedule posts at specific times.

### 4. The Memory: Notion or Obsidian
AI forgets. I use **Notion** as my single source of truth. All client briefs, brand voices, and past work are stored here. The AI agents pull context from Notion via API or simple text prompts, ensuring consistency across projects.

## A Concrete Workflow: The "Lead Gen" Agent

Let’s say a client needs 50 qualified leads for their SaaS product. Here’s how I build the agent:

1.  **Define the Input:** I create a Notion database with fields for Company Name, Industry, Revenue, and Tech Stack.
2.  **Build the Search Agent:** I use a tool like **Apify** or **Bright Data** to scrape LinkedIn or public directories based on specific criteria (e.g., "CTOs at companies with 50-200 employees using Salesforce").
3.  **Enrich the Data:** The agent takes those names and uses an API like **Clearbit** or **Hunter.io** to find email addresses.
4.  **Qualify with AI:** I feed the raw data into an AI agent with a prompt like: *"Review this company’s website. Is their tech stack modern? Do they seem like a good fit for our client? Rate them 1-5."*
5.  **Output:** The agent filters out scores below 4 and formats the rest into a clean CSV for my client.

**Time saved:** What used to take me 10 hours now takes 20 minutes of setup and 5 minutes of review.

## The One Honest Limitation: The "Hallucination" Tax

The biggest trade-off with AI agents is **verification cost**.

AI agents are confident, even when they’re wrong. In my lead gen example, an agent might hallucinate a CEO’s name or misidentify a company’s tech stack. If I send that data to a client without checking, I lose trust.

So, I always build a "Human-in-the-Loop" step. I don’t trust the agent to send the final email. I trust it to *draft* the email. I review the draft, tweak the tone, and hit send.

This means I’m not fully automated. I’m **augmented**. The agent handles the volume; I handle the nuance. If you try to go 100% autonomous too early, you’ll make expensive mistakes. Start with 80% automation, 20% human review.

## How to Start Today

You don’t need to be a developer. Here’s your first step:

1.  Pick **one** repetitive task you do weekly (e.g., formatting blog posts, researching competitors, scheduling social media).
2.  Write a detailed prompt for that task. Be specific about tone, format, and constraints.
3.  Use a no-code tool like **Make.com** to connect that prompt to a source (like a Google Sheet or an email).
4.  Run it once. Review the output.
5.  Refine the prompt. Repeat.

## Final Thought

Freelancing with AI agents isn’t about working less; it’s about working smarter. You’re no longer the typist. You’re the director.

The market is shifting. Clients don’t just want your time; they want your system. By building these agents, you’re not just completing tasks—you’re building assets that can scale beyond your hours.

Start small. Verify everything. And never stop learning how to talk to your new "team."
