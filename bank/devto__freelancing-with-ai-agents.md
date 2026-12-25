# Freelancing with AI agents

# Freelancing with AI Agents

I started freelancing with AI agents after realizing that repetitive coding tasks could be automated. I built a small pipeline using Python, the OpenAI API, and LangChain to create a code‑generation agent that writes unit tests for Flask projects. The agent runs inside a Docker container, and I expose it through a simple FastAPI endpoint that accepts a JSON payload with the function signature and returns the generated test file.

## Choose a niche  
I focused on back‑end web development because the market needs frequent CRUD operations and API scaffolding. My rate is $55 per hour, and a typical feature takes about 8–10 hours of human effort, which translates to 4–5 hours of agent‑assisted work after the initial setup.

## Set up the agent framework  
I installed LangChain (v0.0.312) and used the OpenAI GPT‑4 model via the `OpenAIChatModel` class. I wrote a prompt that instructs the model to “generate a complete set of pytest unit tests for the given Flask route, following the project’s existing test style.” I stored the prompt in a separate YAML file to keep it editable without code changes. The agent runs on a modest 2‑core VM with 4 GB RAM; I monitor CPU usage with `htop` and keep logs in a rotating file using `loguru`.

## Test and iterate  
Before offering the service to clients I ran 15 test cases covering typical routes, authentication flows, and error handling. The success rate after refinement was about 85 %, meaning that 12 of 15 generated tests required only minor manual tweaks. I logged each iteration in a GitHub repository, tagging commits with “agent‑test‑run” to track progress.

## Pitch to clients  
I created a concise proposal template that outlines the problem, the AI‑assisted solution, the expected delivery time (e.g., 2–3 days for a medium‑size feature), and the cost breakdown. I mention that the agent reduces manual coding by roughly 60 % and that I will review every output before it is merged. The template also includes a clause that allows the client to request up to two rounds of revision at no extra charge.

## Manage expectations  
I always state that the agent handles boilerplate and test generation, but it does not replace deep architectural decisions or domain‑specific business logic. To keep quality high I run a static analysis step with `pylint` after the agent returns code, and I require a human review of any generated test suite before it is executed in CI.

## Pricing model  
For a typical 8‑hour feature I charge $440 (8 hours × $55). I also offer a “per‑test” option at $5 per test, which is useful for clients who need only test coverage without full feature development. Invoices are generated automatically via Stripe, and I set payment terms of 30 days from receipt.

## Limitation  
A honest trade‑off is the need for ongoing prompt maintenance; as models are updated, the phrasing that yields the best output can shift, requiring periodic re‑testing and adjustment of the YAML prompt. This adds a small overhead that can erode the time savings if not budgeted for.

By following these concrete steps — selecting a focused niche, building a reproducible agent stack, validating outputs, and communicating clear expectations — I have been able to sustain a steady stream of AI‑augmented freelance projects while keeping my workload manageable.
