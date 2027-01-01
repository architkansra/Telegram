# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-Off

I stopped selling hours when I started using AI agents. My freelance business now runs on a simple shift: I define the outcome, configure the agent to chase it, and I audit the result before the client ever sees it. This is how I actually do it, not what I think might work.

## The setup

I work primarily as a technical content and automation freelancer. My stack consists of three pieces: an orchestration layer that chains prompts and API calls, a headless browser controller that can log into portals and scrape structured data, and a vector database where I store each client's style guide, past deliverables, and brand voice examples. I do not use a single off-the-shelf "freelance agent" product. I glue together scripts and services so the agent has context about the client before it generates anything.

## The client intake

When a new client signs a contract, I run them through a fixed intake form. I ask for:

- The exact deliverable (for example: four technical blog posts, a Zapier-style integration guide, or a set of API documentation pages)
- The target audience and their technical level
- Three examples of content they already like
- Any internal tools or logins the agent will need to access

I paste those answers into the client's project folder in the vector database. That folder becomes the agent's long-term memory for the engagement.

## The production workflow

Step one is research. I tell the agent to crawl the client's public documentation, read their last five published posts, and pull competitor URLs from the intake form. The agent returns a structured outline with citations. I spend about fifteen minutes checking that the citations actually exist and that the outline matches the client's stated goals.

Step two is drafting. I run the agent with a system prompt that includes the client's style guide from the vector store. The agent writes the first draft in Markdown, including code blocks where relevant. A 1,200-word technical article that used to take me four hours to draft now takes the agent about eight minutes. I do not send that draft to the client.

Step three is human review. I read the draft line by line. I check code blocks by running them in a local environment. I verify that the tone matches the client's previous work. I typically rewrite 20 to 30 percent of the agent's output and delete any paragraphs that sound generic.

Step four is delivery. I upload the final file to the client's project portal and send a short summary of what changed from the outline. The whole cycle—from intake to delivery—takes me about two hours per article, compared to six or seven hours when I wrote everything from scratch.

## Pricing and positioning

Because the agent handles the first draft, I price by project rather than by hour. I charge a flat fee per deliverable that reflects the value to the client, not my keystrokes. For example, I might charge $900 for a technical guide that includes research, drafting, and one revision cycle. My effective hourly rate has gone up, but my capacity has also increased. I can manage three active clients where I used to manage one, because the agent absorbs the blank-page phase of each project.

## The honest limitation

Agents are confident about things they do not know. Mine has invented API endpoints, misquoted documentation, and written code that imports packages that do not exist. Because of that, I never let an agent send a final deliverable directly to a client. The trade-off is that I spend as much time auditing agent output as I used to spend writing the first draft myself. The time savings are real, but they come with a permanent proofreading tax.

If you are considering this model, start with one repeatable deliverable and one client. Build the agent around
