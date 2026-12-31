# Freelancing with AI agents

# How I Actually Use AI Agents to Freelance (Without Losing My Mind)

I used to think "AI agents" meant I’d be replaced by a robot writing code in my sleep. I was wrong. The real shift wasn’t about replacement; it was about delegation.

Here is exactly how I structure my freelance workflow using AI agents, the specific tools I rely on, and the one trade-off that costs me time every single week.

## The Setup: Three Specific Agents, Not One Magic Box

I don’t use a single "do everything" AI. I use three distinct agents, each with a strict job description. This prevents the "hallucination drift" where an agent starts writing marketing copy while you asked it to debug Python code.

### 1. The Research Agent (Perplexity Pro)
**Job:** Gather context.
Before I write a single line of code or draft a proposal, I use Perplexity to aggregate current best practices. I don’t ask it to *write* the solution; I ask it to *summarize* the top 5 GitHub repositories for a specific library or the latest Stack Overflow consensus on a bug.

*   **Why:** It gives me citations. I can verify the source.
*   **The Step:** I paste my problem statement. I filter by "Recent" and "High Quality." I export the top 3 sources into a Notion page.

### 2. The Coder Agent (Cursor or GitHub Copilot Workspace)
**Job:** Draft the solution.
I don’t just chat with an LLM. I use an agent that can *edit* files. In Cursor, I open my project folder and give the agent a clear, imperative prompt: *"Refactor this function to handle null values safely, using TypeScript interfaces."*

*   **Why:** The agent sees my entire codebase context. It doesn’t guess; it reads.
*   **The Step:** I review the diff. I run the tests. If they pass, I merge. If not, I refine the prompt with specific error logs.

### 3. The Editor Agent (Grammarly or Hemingway App)
**Job:** Polish the deliverable.
When I write client emails or documentation, I use a dedicated editor agent. It doesn’t change my voice; it fixes grammar, readability, and tone.

*   **Why:** I’m a developer, not a copywriter. This agent ensures my proposals look professional.
*   **The Step:** I paste the draft. I set the tone to "Professional but Approachable." I accept only the suggestions that improve clarity.

## The Concrete Workflow: A Day in the Life

1.  **Morning:** I receive a client request: "Build a REST API for user authentication."
2.  **Research:** I ask Perplexity: *"Best practices for JWT authentication in Node.js 2024."* I save the top 3 articles.
3.  **Drafting:** I open Cursor. I create a new project. I prompt the agent: *"Create a Express.js server with JWT authentication, including login, register, and refresh token endpoints."*
4.  **Review:** The agent generates the code. I read through it. I notice it’s missing input validation. I prompt: *"Add Zod validation for the login payload."*
5.  **Testing:** I run the tests. They pass.
6.  **Delivery:** I use the Editor Agent to draft the client email explaining the deliverables. I send it.

## The Honest Limitation: The "Context Window" Trap

Here’s the trade-off: **AI agents are terrible at remembering long-term project history.**

If I start a project on Monday and come back on Wednesday, the agent often forgets the specific architectural decisions I made on Tuesday. I have to re-explain the context every time I switch tasks. This costs me 15–20 minutes of "re-onboarding" time per project.

**My Fix:** I keep a `CONTEXT.md` file in every project folder. It lists the tech stack, key decisions, and current status. I feed this file to the agent at the start of every session. It’s not elegant, but it works.

## Tools I Use Daily

*   **Perplexity Pro:** For research.
*   **Cursor:** For coding agents.
*   **Notion:** For storing research and context.
*   **Grammarly:** For editing.

## Final Thought

AI agents don’t replace freelancers. They replace *busywork*. My value isn’t in writing code from scratch; it’s in knowing *what* to build, *why* to build it, and how to verify the agent’s output. The agent is my junior developer. I am the senior engineer reviewing the code.

If you’re just letting the AI write everything without review, you’re not freelancing. You’re curating. Review everything. Always.
