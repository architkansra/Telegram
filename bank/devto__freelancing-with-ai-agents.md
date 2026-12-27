# Freelancing with AI agents

# Freelancing with AI Agents: My Workflow and the Trade-Offs

I was billing $75 an hour to copy data from PDFs into spreadsheets. That work is gone now, not because I stopped doing it, but because I built an agent that does it in fifteen minutes.

Here is how I run freelance client work with AI agents, what I charge, and where I still step in manually.

## The setup I actually use

I do not rely on one magic prompt. I run a small pipeline of agents, each with a single job:

1. **Intake agent** — reads the client brief and turns it into a structured spec with deliverables, file formats, and acceptance criteria.
2. **Research agent** — pulls public documentation, competitor examples, or source data based on the spec.
3. **Build agent** — writes code, drafts copy, or transforms data according to the spec.
4. **Review agent** — checks the output against the acceptance criteria and flags anything missing.

My stack is ordinary: Python for glue code, an orchestration framework for chaining calls, a vector database for client context, and an LLM API for reasoning. I keep client files in a private bucket and never paste sensitive credentials into a prompt.

## A typical project flow

**Step 1: Sell the outcome, not the agent**

When I pitch, I say I will deliver a working dashboard, a cleaned dataset, or a set of landing pages by Thursday. I do not mention agents unless the client asks. Clients buy results, not your tool stack.

**Step 2: Lock the brief in writing**

I use a simple intake form. The client answers: what is the input, what is the desired output, what does success look like, and what is the deadline. I paste those answers into the intake agent, which outputs a JSON spec I can reference later.

**Step 3: Run the build agent with guardrails**

I give the build agent the spec plus any source files. It writes the first version. I set a hard rule: the agent writes to a staging folder only. It never deploys, never sends emails, and never touches production credentials.

**Step 4: Review with the review agent**

The review agent compares the output to the original spec. It returns a pass/fail list. If it fails, I feed the errors back to the build agent. I usually loop two or three times.

**Step 5: Human QA before delivery**

I personally open every file, run every script, and read every line of client-facing copy. Then I deliver.

## Numbers from my own work

- A PDF-to-spreadsheet job that used to take me four hours now takes forty-five minutes, including my review time.
- I charge the same project rate as before, which means my effective hourly rate went up roughly four times on that type of work.
- Agent API costs run between $2 and $12 per project, depending on document length. I bill the client a flat project fee and absorb the token cost.
- I can now take on three small retainer clients in the time it used to take me to handle one.

## The honest limitation

Agents are bad at edge cases they have never seen. If a client’s PDF has handwritten notes, a weird table layout, or a non-standard header, the build agent will confidently produce garbage. I do not let agents deliver directly to clients. My trade-off is speed versus control: I move faster, but I still have to review everything before it leaves my computer.

## Pricing without overpromising

I price by project, not by hour. If an agent cuts the work from twenty hours to two, the client still pays for the value of the result, not my time saved. I only mention automation if a client asks how I can turn things around quickly. Even then, I
