# Agent pipelines

# How I Stopped Losing Hours to Multi-Step Agent Pipelines

Agent pipelines sound elegant on paper: one agent gathers research, another drafts content, a third edits, a fourth publishes. In practice, the first time I built one, it took a single blog post and turned it into four hours of babysitting. The research agent hallucinated sources. The drafting agent ignored the brief. The editor agent rewrote everything into corporate mush. And the publisher pushed a broken draft live.

That was two years ago. Today, the same pipeline produces a usable first draft in about twelve minutes, with my hands on it for maybe three. The difference wasn't a better model. It was architecture.

## The Problem With "Smart" Pipelines

Most people design agent pipelines like assembly lines: each step passes its entire output to the next. Research agent hands over two thousand words of notes. Drafting agent reads all of it. Editor reads the draft plus the notes. Context explodes. Costs explode. Quality tanks.

The fix was embarrassingly simple: **pass less, not more.**

Each stage should receive only what it needs, in a structured format, with an explicit contract about what it must produce.

## My Current Five-Stage Pipeline

Here's what runs every morning before I check email. It's not theoretical. It's a shell script and a folder of prompt templates.

### Stage 1: Source Collector

- **Input:** A topic keyword and a list of 5-10 seed URLs I've vetted.
- **Tool:** A fetcher that pulls raw HTML, strips boilerplate, and saves clean text to `/sources/{topic}/{slug}.md`.
- **Constraint:** Maximum 3,000 words per source. Anything longer gets truncated at the 3,000-word mark with a note.
- **Output:** A manifest file listing source files, word counts, and a one-sentence summary of each.

I do not let the agent summarize during collection. Summarizing too early loses nuance. The manifest is just metadata.

### Stage 2: Research Synthesizer

- **Input:** The manifest and the source files, but only up to 8,000 words total. If sources exceed that, I chunk and run synthesis twice, then merge.
- **Prompt contract:** "Extract the 7 most specific, non-obvious claims supported by the sources. For each, cite the source file and include one direct quote under 25 words. Flag any contradictions between sources."
- **Output:** A structured JSON file: `claims[]`, each with `claim`, `source`, `quote`, `confidence` (high/medium/low).

This is the most important stage. Everything downstream depends on it. The JSON contract means later stages don't have to parse prose.

### Stage 3: Outline Builder

- **Input:** The claims JSON and a target audience description (e.g., "WordPress freelancers who've never automated anything").
- **Prompt contract:** "Produce an H2/H3 outline with 5-7 sections. Each section must reference at least one claim by index. Include one section for limitations or trade-offs. No section may exceed 400 words in the final draft."
- **Output:** Markdown outline with claim references in brackets, e.g., `[claim 3]`.

The word-limit constraint is what prevents the drafting agent from wandering. I learned this the hard way.

### Stage 4: Drafter

- **Input:** Outline + the specific claims referenced in each section, pulled from the JSON. Not the full claim set. Just the ones the outline uses.
- **Prompt contract:** "Write the section in first-person practitioner voice. Use the claim as the core fact. Add one concrete detail (number, tool, step) that the sources don't contain but that reflects real experience. Do not invent statistics. If you're uncertain about a detail, write [VERIFY]."
- **Output:** Draft sections, one file per section.

The `[VERIFY]` tag is critical. It gives me a greppable list of things to check. Most pipelines fail because agents confidently fill gaps. This one flags them.

### Stage 5: Assembler and Quality Gate

- **Input:** All section drafts + a style checklist.
- **Checks (automated, not agentic):**
  - No banned phrases (I keep a list: "in today's fast-paced world", "game-changer", "delve into", etc.)
  - Every `[VERIFY]` tag logged to a review file
  - Word count per section under 400
  - At least one limitation or trade-off section present
  - No duplicate sentences across sections (basic trigram comparison)
- **Output:** Assembled draft + review file. Human approval required before publish.

The assembler is a script, not an agent. I stopped trusting LLMs for final assembly after one produced a beautifully formatted post with the wrong headline.

## The Honest Limitation

This pipeline works well for **factual, structured content** where sources exist and claims can be extracted. It fails badly for:

- Opinion pieces where the value is in the author's unique perspective. Agents can't synthesize your actual experience. They'll fake it convincingly, which is worse than not having it.
- Topics with thin or paywalled sources. Garbage in, structured garbage out.
- Anything requiring real-time data. The pipeline is async by design. If your topic changes weekly, this isn't the right tool.

For those cases, I still write by hand. The pipeline handles maybe 60% of my content volume. The other 40% is better without it.

## Three Mistakes I Made So You Don't Have To

**1. Passing full context everywhere.** Early versions fed every source to every stage. Token costs were 8x higher and quality was lower because later stages got distracted by irrelevant material. Scoped context fixed both.

**2. No contracts between stages.** When Stage 2 produced freeform prose, Stage 3 had to re-interpret it, introducing drift. JSON with explicit fields eliminated an entire class of errors.

**3. Trusting the agent's quality judgment.** I used to have a "final review agent" that approved or rejected drafts. It approved everything, including a post that recommended a tool I'd never used. Automated checks (banned words, word counts, VERIFY tags) are blunt but reliable. LLM judgment calls on its own output are not.

## If You're Starting From Scratch

Don't build five stages on day one. Start with two:

1. **Collector + Synthesizer** producing a claims file.
2. **Drafter** that consumes claims and produces sections with `[VERIFY]` tags.

Run that manually for two weeks. You'll learn where your sources break, which claims agents misread, and what "concrete detail" actually means for your niche. Then add the outline stage and the assembler.

The pipeline I have now took about six weeks of iteration. The first version took an afternoon and was useless. The difference was every failure taught me where the contract between stages was too loose.

Agent pipelines aren't magic. They're plumbing. Get the interfaces right and the intelligence follows. Get them wrong and you'll spend your saved hours
