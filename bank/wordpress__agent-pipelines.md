# Agent pipelines

# Building Agent Pipelines for Automated WordPress Content

I run a small network of content sites that earn through affiliate links and display ads. The bottleneck was always production speed. Writing every post myself meant I could publish maybe two articles a week. Using a single AI prompt gave me drafts, but they needed so much editing that I saved almost no time. What actually worked was splitting the work into an agent pipeline—a chain where each agent handles one specific job and hands the output to the next.

## What an Agent Pipeline Means in Practice

An agent pipeline is not one chatbot that does everything. It is a sequence of specialized agents. In my setup, one agent researches a keyword, another writes the draft, a third checks on-page SEO, and a fourth publishes directly to WordPress. Each agent gets a narrow prompt, a defined input, and a defined output. If one agent fails, I can fix that step without rewriting the entire article.

## The Pipeline I Use

Here is the exact flow I run for a standard informational post:

**Step 1: Topic intake**  
I keep a Google Sheet with target keywords, target word counts, and affiliate products to mention. A script reads the next row and passes the keyword to the pipeline.

**Step 2: Research agent**  
This agent takes the keyword, pulls the top competing pages, and extracts their headings, word counts, and missing subtopics. It outputs a brief with five to seven recommended sections and a list of questions the article should answer. I use a search API for this step, but any tool that returns SERP data works.

**Step 3: Writing agent**  
The writer receives the brief and the keyword. It produces a draft with an introduction, the recommended sections, and a conclusion. I set a hard limit of around 1,200 to 1,500 words so the article stays focused. The agent also inserts placeholder brackets where affiliate links should go, such as `[AFFILIATE_LINK: product name]`.

**Step 4: SEO agent**  
This agent scans the draft for the primary keyword in the title, first paragraph, and at least two subheadings. It checks meta description length, suggests internal link targets from my existing sitemap, and flags keyword stuffing. It returns a score from 0 to 100. I do not publish anything below 80.

**Step 5: WordPress publisher agent**  
Using the WordPress REST API, this agent creates a new post, sets the status to draft, assigns the category, and inserts the body text. It does not hit publish automatically. I review the draft in the WordPress dashboard, swap in my affiliate links, and schedule it.

## Tools and Numbers

I orchestrate the pipeline with a Python script running on a VPS. The script calls an LLM API for each agent, passes JSON between steps, and logs every run to a database so I can see where failures happen. The full pipeline takes roughly eight to twelve minutes per article, depending on length. My cost per article is usually between ten and thirty cents in API fees, not counting the VPS and search API subscriptions.

Before the pipeline, I was spending about three hours per published post. After the pipeline, my active time dropped to about twenty minutes per post—mostly link insertion and a final read-through. I went from publishing two articles a week to ten or twelve without hiring writers.

## The Honest Limitation

The pipeline is faster, but it is not hands-off. Agents sometimes hallucinate statistics, repeat phrases, or ignore the tone I want. I still need a human to read every draft before it goes live, and debugging a broken step in the middle of the chain takes longer than fixing a single bad prompt. If you expect to set it up and walk away, you will publish
