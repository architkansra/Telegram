# Freelancing with AI agents

# Freelancing With AI Agents: My Daily Workflow

I started using AI agents to handle the repetitive parts of my freelance work. An agent, in my setup, is a tool that can take a goal, break it into steps, and use other tools—like a web browser, a code editor, or a file system—to finish those steps without me clicking every button. I do not use them to replace my judgment. I use them to remove the administrative drag between a client brief and a first draft.

Here is how I work, the tools I rely on, and the one trade-off I accept.

## My core stack

I run three agent types in my workflow:

- **Research agent:** A headless browser agent that visits URLs, reads pages, and dumps structured data into a spreadsheet. I point it at competitor sites and let it pull pricing, feature lists, and technology stacks.
- **Coding agent:** A local agent that scaffolds project folders, writes boilerplate, and generates config files based on a prompt I give it.
- **Document agent:** A local agent that reads client briefs, extracts requirements, and writes a checklist of missing information before I reply to the client.

I do not pay for a single "all-in-one" freelance platform. I glue these together with Python scripts and a vector database that stores notes from past projects so the agents can reference similar work I have done before.

## A typical project, step by step

**1. Intake and scoping**
When a client sends a brief, I paste it into the document agent. It returns a list of requirements and a list of questions. Example output: "Client needs a landing page with a contact form, Stripe integration, and mobile navigation. Missing: preferred color palette, deadline, and whether copy is provided." I send the missing-item list to the client before I quote.

**2. Research**
For a recent e-commerce site build, I gave the research agent five competitor URLs. It visited each page, extracted pricing tiers and checkout flows, and produced a CSV with 40 rows of data. That would have taken me about two hours manually. The agent finished in eight minutes.

**3. Scaffolding**
I tell the coding agent: "Build a Next.js project with Tailwind, a contact form route, and a Stripe webhook handler." It creates the folder structure, installs dependencies, and writes the files. I review every file before I write a line of custom logic.

**4. Drafting and QA**
The agent writes the first pass of repetitive code—form validation, API route skeletons, CSS utility classes. I run the project locally, test the routes, and fix errors. I never ship agent-generated code without running it myself.

**5. Delivery**
I push to a repository, record a short walkthrough, and send the link to the client. The agent does not talk to clients. I handle all communication, pricing, and final approval.

## Numbers that matter

Before I used agents, a standard landing page took me about 14 hours from brief to first deliverable. Now it takes about six hours. My hourly rate has not changed, but my effective rate per project has gone up because I spend less time on boilerplate and more time on client-specific design decisions.

I also track agent errors. Roughly one in five research summaries contains a hallucinated detail—a wrong price, a feature that does not exist, or a broken URL. I treat agent output as a draft, not a fact.

## The honest limitation

The biggest trade-off is audit time. I save hours on drafting, but I spend those saved hours checking the agent’s work. If I skip the review, I ship mistakes. The agent is fast, but it is not careful. I am careful, so I remain the bottleneck. That is the point. I use agents to move faster, not
