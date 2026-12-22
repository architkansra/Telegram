# AI workflows

# AI Workflows That Work Across Any Timeframe

I built my first AI-assisted workflow in the early days of accessible large models, and what started as a simple experiment has become a reliable part of how I handle repetitive writing, research, and data-organization tasks. The goal wasn’t to chase every new release, but to create a structure that stays functional regardless of which model is sitting at the top of the leaderboard.

### The core structure I use

Every workflow I set up follows the same three-phase pattern. It’s not fancy, but it’s held up for years without needing a full rebuild.

**1. Input definition** – I start by deciding exactly what the system needs to produce. If I’m generating article outlines, I list the required sections, the target word count per section, and any constraints (tone, banned phrases, reference requirements). This step takes me about five minutes, and it’s the difference between a workflow that spits out unusable text and one that gives me a solid starting point.

**2. Prompt engineering as code** – I don’t write prompts in freeform chat every time. Instead, I treat the prompt like a small script: system instructions, user context, and output format are separated. I use a consistent structure that looks like this:
- `System: You are a [role]. Follow these formatting rules: ...`
- `User: [specific task, e.g., “Generate a comparison table of X vs Y based on these three criteria.”]`
- `Output: JSON with keys [list]`

I keep these prompts in plain-text files under version control. That way, I can update the model name or API endpoint without rewriting the logic.

**3. Post-processing and handoff** – Raw LLM output almost always needs a light edit. I run the output through a simple filter—either a Python script that checks for required sections, or a manual pass where I verify facts against my own notes. The last step is exporting to the format I actually use: a markdown file for publishing, a CSV for data, or a plain-text email.

### Tools that have stayed useful

I’ve found that the specific model matters far less than the surrounding infrastructure. Over the years, I’ve settled on a small, stable toolkit:

- **A capable large language model** (I rotate between available options, but the workflow doesn’t depend on any single one’s quirks).
- **A scripting environment** – Python is my default, primarily for the post-processing step. A simple `requests` call or a local `subprocess` invocation is all I need.
- **A file-organization system** – I keep all prompts, input data, and output in a single directory, organized by task type. No fancy database required; a flat structure with clear naming conventions has been sufficient.
- **An automation trigger** – This could be a cron job, a simple button in a local UI, or a keyboard shortcut. The point is that running the workflow takes one action, not a sequence of decisions.

### One honest limitation

The workflow I described saves me significant time on repetitive tasks, but it’s not a replacement for deep, original thinking. The LLM is excellent at restructuring, summarizing, and formatting information that already exists in some form. When I need to synthesize genuinely new insights or analyze a situation with no prior data, I still do the heavy lifting myself. The trade-off is that I get speed and consistency on the predictable side of my work, but I accept that the creative, zero-to-one moments still require my direct attention.

### Getting started if you want to try it

If you’d like to set up something similar without investing a lot of time upfront, here’s a concrete first step: choose one recurring writing task you do (a weekly report, a client update, a content outline) and write a prompt that includes exactly what you want
