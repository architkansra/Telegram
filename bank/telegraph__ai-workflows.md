# AI workflows

# A Repeatable AI Workflow for Research and Writing

I’ve settled on a four-stage process that has stayed useful across years of shifting models and platforms. It’s not a magic button, but a series of deliberate steps I run every time I need to turn raw information into a structured piece of writing.

**Stage 1: Input Definition**
I begin by gathering all source material in one place. That might be PDFs, notes, a handful of bookmarked articles, or transcribed calls. I use a dedicated project folder in Notion and tag each source with a one-word theme. This keeps context visible without having to hunt through tabs.

**Stage 2: Prompt Engineering**
Rather than typing open-ended questions, I use a consistent prompt skeleton. For analysis, I ask the model to output a JSON block with fields: summary, key arguments, evidence gaps, and recommended next steps. For drafting, I specify tone, audience, word count range, and format. I’ve found that fixing the output structure upfront saves more time than editing later.

**Stage 3: Iteration and Refinement**
I run the first pass, then review the output against the source material. If something feels off, I don’t start over—I add a targeted follow-up prompt, such as “Highlight where the model contradicts the original study on page 3.” This keeps the workflow moving without losing accuracy.

**Stage 4: Export and Review**
The final output lands in the format I need: a Notion draft, a markdown file, or a brief email. I always do a last read-through, not to catch AI hallucinations—those are rare with the structure I use—but to ensure the voice matches what I’d write myself.

**One honest limitation:** The workflow relies on the model’s context window. If I’m pasting more than about 15,000 words of source material, I have to chunk the input and merge the results manually. It’s a small trade-off for the consistency the rest of the process provides, and I’ve learned to plan around it by splitting large projects into themed sub‑files from the start.

The whole thing takes me about ninety minutes from start to publishable draft, and the repeatable structure means I can hand off a project to a colleague and they’ll follow the same steps without needing a tutorial. It’s not fancy, but it’s held up because it’s built on clear inputs, predictable outputs, and a final human check that respects the work.
