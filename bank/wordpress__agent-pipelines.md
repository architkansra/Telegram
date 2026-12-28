# Agent pipelines

# Building Agent Pipelines for Automated WordPress Earnings

I stopped writing every WordPress post by hand after my first agent pipeline paid for itself in ten days. Not because I discovered some magic prompt, but because I chained three agents together so they handed work off like an assembly line. The first agent researched keywords, the second drafted the article, and the third formatted and published it to WordPress. I only stepped in to approve the final draft.

Here is how I build these pipelines, what tools I use, and where they break.

## What an agent pipeline actually is

An agent pipeline is not a single chatbot. It is a sequence of autonomous agents, each with one job and one set of tools. The output of Agent A becomes the input of Agent B. If Agent A finds a low-competition keyword, Agent B receives that keyword and writes an outline. Agent C receives the outline and writes the post. Agent D publishes it. None of them know the full picture; they only know their station.

I run mine on n8n for orchestration, OpenAI’s API for the language models, Serper.dev for search results, Google Sheets for the queue, and the WordPress REST API for publishing. I keep a Make.com scenario as a cold backup if n8n goes down.

## The pipeline I use for WordPress content

I build pipelines around content that earns through affiliate links and display ads. The goal is to move from a raw keyword to a published, monetized post without touching the WordPress editor.

### Step 1: The intake queue
I maintain a Google Sheet with three columns: keyword, target domain authority, and status. When I set a row to "ready," n8n triggers the pipeline. I usually queue twenty to thirty keywords per batch.

### Step 2: Research agent
This agent takes the keyword, runs a search through Serper.dev, and pulls the top five results. It extracts the headings, word counts, and main angles from each page. It outputs a brief in Markdown:

- Primary keyword
- Search intent
- Top three competing headlines
- Recommended word count range
- Gaps the competition missed

I set a hard limit of 2,000 tokens for this step. Longer research briefs waste money without improving the draft.

### Step 3: Outline agent
The outline agent receives the research brief and builds an H2/H3 structure. It must include the primary keyword in the first H2, at least one FAQ section, and a "Best Alternatives" section where I can insert affiliate links. It outputs JSON so the next agent can parse it reliably.

### Step 4: Draft agent
This agent writes the article section by section, not all at once. It reads each heading from the outline and generates 300 to 500 words per section. Section-by-section writing keeps the tone consistent and prevents the model from losing the thread in a 2,000-word post.

I instruct it to:
- Write at an eighth-grade reading level
- Avoid passive voice where possible
- Include one concrete example per major section
- Leave bracketed placeholders like `[INSERT AFFILIATE LINK HERE]`

### Step 5: Edit and monetize agent
Before publication, a fourth agent scans the draft for:
- Missing meta description (writes one if absent, under 160 characters)
- Missing alt text on image placeholders
- Affiliate link placeholders (it flags them but does not insert actual links; I do that manually to stay compliant with affiliate program terms)
- Readability flags (sentences over twenty-five words get split)

This agent returns a cleaned Markdown file and a checklist of manual tasks. Usually, that checklist has two or three items.

### Step 6: Publish agent
The final agent pushes the
