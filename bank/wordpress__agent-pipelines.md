# Agent pipelines

# How I Built an Agent Pipeline That Runs While I Sleep

The first time I let an agent pipeline run overnight, I woke up to $87 in affiliate commissions and three new email subscribers. I did not write a single word that morning. The pipeline had found a keyword, drafted a review, edited it, published it to my site, and scheduled the social shares while I was asleep.

An agent pipeline is a chain of autonomous workers where the output of one agent becomes the input for the next. Instead of prompting one AI to do everything, you split the job into specialist roles. I run four pipelines on my sites, and each one handles a specific part of the content-to-revenue loop.

## My stack

I use CrewAI to orchestrate the agents, Serper.dev for search results, Make.com as the glue between services, and the WordPress REST API for publishing. Payments flow through Stripe, and I track performance with a simple Google Sheet connected via Make. The total API cost runs about $12 per month per pipeline.

## The pipeline I use most often

**Step 1: Research agent**
The agent takes a niche seed—say, "camping gear for beginners"—and searches for long-tail keywords with low competition. It outputs a list of ten topics with estimated search intent and a difficulty score.

**Step 2: Writer agent**
The writer receives one keyword and produces a 1,200-word product review. It includes an introduction, a comparison table, three product recommendations with affiliate links, and a buying guide section. I give it a tone guideline: helpful, not salesy.

**Step 3: Editor agent**
A second agent checks the draft for grammar, formatting, internal linking opportunities, and affiliate disclosure placement. It flags anything that looks thin or generic and returns a clean version.

**Step 4: Publisher agent**
The final agent posts the article to WordPress as a draft, assigns the category, sets the featured image from a royalty-free source, and pushes the link to my social scheduling tool.

**Step 5: Monitor agent**
Once a week, a monitoring agent checks click-through rates and commission data. If a post has zero clicks after fourteen days, the agent moves it to a "rewrite" queue instead of leaving it idle.

## What the numbers look like

One pipeline produces roughly three to five articles per week. From keyword to live post, the whole process takes about eight minutes. I have seen individual pipelines earn between $200 and $900 per month depending on the niche and how many affiliate programs I have joined. The math works because the marginal cost of publishing another article is near zero once the pipeline is built.

## The honest limitation

This is not passive income. It is leased income. When an API changes its response format or a merchant site updates its structure, the research agent breaks and starts returning empty results. I spend about two hours a month fixing broken connections and rewriting prompts rather than building new pipelines. If you are not willing to do that maintenance, the earnings will flatline.

The advantage is that the system does not take days off. While I am sleeping, eating, or working on something else, the agents are still moving content from idea to published post. That consistency is what separates a pipeline from a one-off experiment.
