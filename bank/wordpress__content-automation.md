# Content automation

# My Content Automation System for WordPress

I run three niche WordPress sites and publish roughly twelve articles per week across them. I used to write every paragraph myself. That worked until it didn't. Now I use a content automation pipeline that handles research, outlining, and first drafts. I still edit every piece before it goes live, but my production time dropped from about four hours per article to roughly forty-five minutes.

Here is the exact system I use, including the tools, the numbers, and the one trade-off I accept.

## Step 1: Collect Ideas in a Single Queue

I start with Feedly. I subscribe to about fifty industry blogs, Reddit communities, and competitor newsletters. When I open my feed each morning, I scan for topics that repeat across multiple sources. If I see the same question in three different places, it goes into my idea queue.

I store everything in Airtable. Each record has:
- The topic
- The source URL
- A target keyword
- Estimated monthly search volume
- Keyword difficulty score

I only move a topic to production if the search volume is between 300 and 1,000 monthly searches and the difficulty score is under 20. That range brings steady traffic without requiring a massive backlink campaign.

## Step 2: Build the Outline Before Writing

I never ask an AI tool to "write a blog post about X." That produces generic fluff. Instead, I build a detailed outline first.

My outline template includes:
- Working title
- Target word count (usually 1,200 to 1,800 words)
- Primary keyword and two secondary keywords
- H2 and H3 headings
- One specific example or case study I want to include
- The call to action at the end

Writing the outline takes me about fifteen minutes. It forces me to decide what the article is actually about before automation touches it.

## Step 3: Generate the First Draft

I paste my outline into an LLM writing tool, section by section. I give it strict constraints for each section: word count, tone (direct and practical, no marketing hype), and a requirement to avoid listicles unless the topic specifically calls for one.

I generate the introduction, then each body section, then the conclusion separately. This takes about ten minutes per article. The output is roughly 60 percent usable. The rest is repetitive, vague, or structurally weak.

## Step 4: Human Edit and Publish

This is where most people fail with automation. They publish the raw output. I do not.

My editing pass follows a fixed routine:
1. I rewrite the introduction and conclusion completely. AI tends to open with "In today's world" or close with generic summaries. I replace those with a specific problem and a clear next step.
2. I cut every sentence that does not add new information. Usually that removes 150 to 250 words from a 1,500-word draft.
3. I add one concrete example from my own experience or from a client project. This is the part readers actually remember.
4. I run the draft through Hemingway to catch passive voice and hard-to-read sentences. I aim for a grade 7 or 8 reading level.
5. I format in WordPress with H2s, short paragraphs, and one image per 500 words.

Total editing time: about twenty-five minutes per article.

## Step 5: Schedule and Distribute

Once the post is scheduled in WordPress, I push the URL to a Make scenario that automatically shares the link to my social accounts and adds it to my next email newsletter. I do not automate the social captions; I write three short variations myself and let the scenario rotate them.

## The Honest Limitation

Automation speeds up production, but it flattens
