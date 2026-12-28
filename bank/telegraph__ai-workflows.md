# AI workflows

# My AI Workflow for Publishing Content While I Sleep

The first time I let an AI workflow publish an article without me touching it, I made $47 while I was asleep. It was not a life-changing sum, but it proved the system could run without me. I run three niche content sites that earn through affiliate links and display ads. For years, I wrote every article myself. It took four hours per piece: keyword research, outlining, drafting, editing, formatting. I was stuck at two articles a week.

Now I use an AI workflow that gets a piece from idea to published in about forty-five minutes. I still publish four articles a week across the sites, and my direct writing time dropped to roughly three hours total. Here is exactly how it is built.

## Step 1: Idea capture in Airtable

I keep a single Airtable base with four columns: topic, source, search volume estimate, and status. Whenever I see a question on Reddit, a forum, or a customer support email that signals real intent, I drop it in. I do not use trending tools. I look for questions people keep asking that have no good answer on the first page of search results.

I aim for a backlog of twenty ideas at all times. If the base drops below ten, I spend one afternoon mining forums and support tickets to refill it.

## Step 2: Research with Perplexity

For each article, I run the topic through Perplexity with a saved prompt that asks it to:

- List the five most common sub-questions readers ask about the topic
- Find three statistics or facts I can verify
- Identify two competing articles and their weaknesses

I copy the output into a Google Doc. I verify every statistic myself before it stays in the brief. AI hallucinates numbers, and I have published one wrong figure in the past. It cost me a correction email and a lost affiliate partnership. I do not skip verification anymore.

## Step 3: Outline generation in Claude

I paste the verified research into Claude with a prompt that tells it to act as an editor for a niche publication. The output is a header structure with word-count targets per section and a note on which affiliate products to mention naturally.

I rewrite the introduction myself. AI intros tend to start with broad, empty statements like "In the modern world..." I replace them with a specific scenario or a direct answer to the reader's question.

## Step 4: Drafting via Make.com

I use Make.com to connect Airtable, Claude, and WordPress. When I move an Airtable record to "Drafting," the scenario:

1. Pulls the outline from Google Docs
2. Sends section-by-section prompts to Claude so the model does not lose context halfway through
3. Assembles the full draft in a Google Doc
4. Creates a WordPress post in draft status

Each section prompt includes a constraint: "Write in short paragraphs. No bullet points longer than one line. No transitional fluff." This keeps the output readable and reduces editing time.

## Step 5: Human edit

I read the draft aloud. I cut any sentence that sounds like it was written by a committee. I add one specific example from my own experience or from a product I have actually tested. I insert internal links to two older articles on the same site. I set the featured image and write the meta description.

This edit takes fifteen to twenty minutes per article.

## Step 6: Publishing and distribution

Once the WordPress post is scheduled, a second Make scenario sends the URL and headline to a Google Sheet that feeds my social media buffer. I write one variation of the social post by hand. The workflow handles the rest.

## The numbers

- Setup time: two weekends
- Articles per week: four
- Time per article: forty-five minutes total, of which I spend about
