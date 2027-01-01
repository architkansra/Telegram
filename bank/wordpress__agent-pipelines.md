# Agent pipelines

# How I Run Agent Pipelines to Publish WordPress Posts Without Touching the Keyboard

I used to treat content like a factory line: keyword research, outline, draft, edit, upload, schedule. It worked, but it consumed my mornings. Now I run agent pipelines instead.

An agent pipeline is a sequence of specialized LLM agents that hand off work to each other. Each agent has one job. The output of one becomes the input of the next. For WordPress post work tied to an automated earning system, that means I feed in a seed idea or product URL and get a published, search-optimized post on the other side without writing a sentence myself.

## The Pipeline I Actually Use

My pipeline runs on n8n for orchestration, connected to the WordPress REST API for publishing. I use two LLM providers—OpenAI’s API and Anthropic’s API—so no single outage kills the system. For long-term context, I store winning outlines and past high-performing posts in Pinecone so later agents can reference what actually converted.

Here is the five-agent sequence:

**Agent 1: Researcher**  
Input: seed keyword or affiliate product URL.  
Job: scrape public product details, pull competing review angles, and extract three pain points buyers mention. Output: a structured brief with facts, not fluff.

**Agent 2: Strategist**  
Input: Researcher brief.  
Job: pick a content angle (comparison, tutorial, or listicle), choose a primary keyword and two secondary keywords, and outline the post with H2/H3 headings. Output: an outline with target word count per section.

**Agent 3: Writer**  
Input: Strategist outline.  
Job: draft the full post in Markdown. It writes an introduction that states the problem, body sections that address each pain point with concrete detail, and a conclusion that nudges toward the affiliate link without sounding like an ad. Output: draft Markdown.

**Agent 4: Editor**  
Input: draft Markdown.  
Job: check for repetitive phrasing, verify that every claim ties back to the Researcher brief, insert internal links to existing posts on the site, and format for WordPress blocks. Output: cleaned Markdown ready for import.

**Agent 5: Publisher**  
Input: cleaned Markdown.  
Job: push the post to WordPress via REST API as a draft, assign the category and tags, set the featured image from a predefined folder, and return the post ID. Output: confirmation and URL.

## What a Run Looks Like

I start by dropping a product URL into a n8n trigger node. The Researcher pulls specs and user complaints. The Strategist decides on a “Product X vs. Product Y” comparison because the data shows buyers are undecided. The Writer produces about 1,800 words. The Editor cuts it to 1,500, adds three internal links, and wraps key phrases in bold. The Publisher creates the draft in WordPress.

I review the draft once, hit publish, and move on. A full run costs roughly $0.40 to $0.70 in API tokens depending on length, and takes about four minutes from trigger to WordPress draft.

## One Honest Limitation

The pipeline is only as good as the Researcher’s inputs. If the source page changes structure or the product details are behind a login, the downstream agents hallucinate specifications or invent features. I still have to spot-check factual claims before publishing, especially for technical products where a wrong number destroys trust.
