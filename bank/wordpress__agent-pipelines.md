# Agent pipelines

# Building Agent Pipelines for Automated WordPress Income

I run agent pipelines that take a keyword and turn it into a monetized WordPress draft without me writing a single paragraph. The setup is boring by design: a sequence of small, specialized agents passing structured data to each other until a post lands in my WordPress dashboard.

Here is how I built it, what it costs, and where it breaks.

## What an agent pipeline is

An agent pipeline is not one chatbot asked to "write a blog post." It is an assembly line. Agent A does research. Agent B builds an outline. Agent C drafts. Agent D edits. Agent E pushes the result to WordPress. Each agent gets a narrow job, a strict output format, and the context it needs—nothing more.

I orchestrate mine with n8n. The language models are called through the OpenAI API. For search I use Serper. State lives in a Google Sheet. Publishing goes through the WordPress REST API.

## The pipeline I use for affiliate content

This is the exact flow I run for informational affiliate posts.

**Step 1: Trigger**
A row gets added to a Google Sheet with a target keyword and a target affiliate program. n8n watches that sheet and starts the pipeline.

**Step 2: Research agent**
Prompt: "Find the top five search results for [keyword]. Extract the main pain points, the common objections, and the products people mention. Output JSON with keys: pain_points, objections, products, sources."

This agent costs about $0.06 per run and takes roughly 45 seconds.

**Step 3: Outline agent**
Prompt: "Using the research below, build a blog outline optimized for search intent. Include an H1, five H2s, and two H3s under each H2. Flag where an affiliate link fits naturally. Output JSON."

**Step 4: Draft agent**
Prompt: "Write the full article based on the outline. Target 1,200 to 1,500 words. Use short paragraphs. Insert the affiliate link under the H2 where it solves the reader's problem. Do not invent statistics. Output Markdown."

**Step 5: Editor agent**
Prompt: "Review the draft for hallucinations, broken affiliate link placement, and readability. Rewrite any paragraph longer than three sentences. Return clean Markdown only."

**Step 6: Publisher**
n8n sends a POST request to `https://mysite.com/wp-json/wp/v2/posts` with the title, content, status set to `draft`, and relevant categories. The post appears in my WordPress dashboard for review.

## Numbers I actually track

- Volume: 12 to 18 pipelines per day.
- Cost per run: roughly $0.40 to $0.60 in API calls, mostly from the draft and editor agents.
- Time from keyword to WordPress draft: under four minutes.
- My time per post: about eight minutes to spot-check and hit publish.
- Published rate: about 70 percent of drafts make it to live without rewriting.

## One honest limitation

The weak link is the editor agent. It catches obvious nonsense, but it misses subtle tone problems and occasionally removes affiliate links it decides look "too promotional." I cannot fully automate the publish button if I want the site to stay trustworthy, so human review stays in the loop. That trade-off means the system is semi-automated, not hands-off.

If you are building this yourself, start with two agents—research and draft—and add the editor only after you see where the drafts fail. More agents mean more failure points, not more money.
