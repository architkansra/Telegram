# Freelancing with AI agents

# Freelancing with AI Agents: A Practical Guide

I’ve been freelancing with AI agents for the past few years, and I’ve learned a set of concrete steps that keep the work flowing without relying on fleeting trends.

## Choosing the Right Framework  
I start by picking a framework that lets me chain models together. **LangChain** works well for me because it supports both local and cloud APIs. I typically run a **GPT‑4** model for reasoning and a **Llama 3** model for domain‑specific tasks. The cost per request is roughly $0.02 for the reasoning model and $0.005 for the domain model, which I track in a simple spreadsheet to keep margins clear.

## Building a Specialized Skill Set  
My first client project involved automating data extraction for a small e‑commerce store. I built a custom tool that:  

1. **Scrapes** product pages using **Playwright**.  
2. **Normalizes** the data with a Python script that applies regex rules.  
3. **Summarizes** the findings with a prompt that asks the model to output a JSON array of key metrics.  

The entire pipeline runs in under two minutes on a modest VM, and I charge $50 per hour for the setup and delivery.

## Creating a Portfolio  
I maintain a public GitHub repository that includes:  

- A README that outlines the problem, the solution, and the expected deliverable.  
- Sample inputs and outputs that demonstrate accuracy.  
- A short video (screen‑recorded) that walks a viewer through the workflow.  

Potential clients can clone the repo, run the scripts, and see the results instantly, which shortens the sales cycle.

## Finding Clients  
I list my services on **Upwork** and **Toptal**, but I also rely on niche communities such as **r/Freelance** and **Indie Hackers**. When a client posts a brief, I send a concise proposal that includes:  

- A one‑sentence description of the AI agent I will deploy.  
- An estimate of the total hours (e.g., “12 hours total, including prompt tuning”).  
- A link to the relevant repo snippet that shows prior work.  

This approach has led to a 30 % conversion rate from inquiry to contract.

## Managing Workflow  
To keep projects organized, I use **Notion** for task tracking and **Zapier** to automate status updates. When a new request lands in my inbox, a Zap triggers:  

1. Adds a card in Notion with the client name and deadline.  
2. Sends a confirmation email with a link to the shared repo.  
3. Logs the hour estimate in a Google Sheet that feeds my invoicing tool (**Wave**).  

This system reduces manual admin time to under 30 minutes per project.

## Scaling the Business  
Once I have a repeatable pipeline, I outsource the data‑scraping component to a junior freelancer who handles the Playwright scripts under my supervision. I allocate 20 % of each project’s revenue to cover their rate, which lets me take on larger contracts without sacrificing quality.

## Honest Limitation  
The biggest trade‑off I’ve encountered is the upfront investment required to design robust prompts. Crafting a prompt that reliably extracts the right data can take 8‑10 hours before the first billable hour is logged. While this investment pays off in consistency, it can delay the start of a new client relationship, especially when the client needs immediate results.

## Quick Checklist for New Freelancers  

- Choose a framework (LangChain, Semantic Kernel, etc.).
