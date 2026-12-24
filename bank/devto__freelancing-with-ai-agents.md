# Freelancing with AI agents

# I Freelance Using AI Agents—Here’s My Workflow

I outsource parts of my freelance client work to AI agents. Not the whole project—just the repetitive research, first drafts, and data formatting that used to eat my mornings.

My stack is an n8n orchestration layer, Anthropic’s Claude for reasoning, and Pinecone for storing client style guides and past work. When a new project arrives, a Typeform submission triggers n8n, which pulls the client’s brand documents from Pinecone and passes them to the agent with a system prompt.

Here is the exact flow I use for a standard writing engagement:

**Step 1: Intake and context loading**
The client fills out a form with the topic, word count, target audience, and tone. n8n grabs the three most recent pieces I published for that client from Pinecone so the agent can match voice and structure.

**Step 2: Research agent**
I run a research agent that takes the topic and finds five relevant source URLs. It summarizes each source into bullet points and flags conflicting claims. This step replaces about two hours of manual searching. I set a hard limit of ten minutes per research run to prevent runaway token costs.

**Step 3: Drafting agent**
A second agent receives the research bullets and the client’s style guide. It produces a first draft with an outline, subheadings, and placeholder citations. I instruct it to never invent statistics. If it cannot verify a number, it must write “[verify]” instead.

**Step 4: Human review**
I read the draft, replace every “[verify]” with a real source or delete the claim, and rewrite the introduction so it sounds like me rather than a model. I typically spend 25 minutes editing a 1,200-word article that the agent assembled in eight minutes.

**Step 5: Delivery**
I upload the final file to the client’s Google Drive folder and send the invoice. n8n logs the job in my spreadsheet so I can track which clients generate the most agent-assisted work.

On pricing, I bill per project, not per hour. A blog post that used to take me four hours at $75 per hour now takes me 45 minutes of total involvement. I still charge the client $300 because they are paying for the outcome and my editorial judgment, not my typing speed. The margin difference goes to me, not the client.

One honest limitation: agents drift. A prompt that worked last month can suddenly produce verbose, off-tone drafts after a model update, and I have to spend an afternoon rewriting instructions. I treat every agent output as a draft that requires my name on it, never as a finished deliverable I can send blind.

If you are freelancing, start with one repeatable task—client research, invoice formatting, or first-draft outlines—and build the agent around that single task. Add more steps only after the first one runs without supervision for a full month.
