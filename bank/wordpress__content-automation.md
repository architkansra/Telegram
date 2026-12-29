# Content automation

# How I Automated My Content Workflow Without Losing My Voice

I used to spend forty hours a week writing blog posts. I’d stare at a blank screen, wrestle with SEO keywords, format headers, and chase down images until my eyes burned. It was exhausting, and frankly, it was unsustainable. If I got sick, the content pipeline stopped. If I burned out, the site went dark.

So, I built a system. Not a magic button that spits out generic fluff, but a structured automation workflow that handles the heavy lifting while I provide the strategic oversight. Here is exactly how I set it up, the tools I use, and the one trade-off I had to accept to make it work.

## The Core Philosophy: Human-in-the-Loop

The biggest mistake people make with content automation is thinking it means "set it and forget it." It doesn’t. It means "set the rules, let the machine draft, and I refine."

My goal wasn’t to replace my voice; it was to remove the friction between having an idea and hitting publish. I wanted to go from zero to a polished post in under two hours, rather than two days.

## Step 1: The Idea Engine (Notion + Zapier)

I start with a simple Notion database for content ideas. Each idea has tags for topic, target keyword, and status.

When I mark an idea as "Ready to Draft," a Zapier automation triggers. It sends the topic and keyword to an AI writing tool (I use a custom GPT interface connected to my WordPress API). The AI doesn’t just write a generic article; it follows a strict prompt template I created:

1.  **Headline:** Generate 5 options based on the keyword.
2.  **Structure:** Use H2s for main sections, H3s for sub-points.
3.  **Tone:** Conversational, first-person, concrete examples.
4.  **Length:** Minimum 1,200 words.
5.  **Call to Action:** End with a specific question to drive comments.

The AI drafts the post and sends it to a "Drafts" folder in WordPress via API.

## Step 2: The Human Polish (My Unique Value)

This is where most automations fail. The AI draft is a skeleton. It’s accurate, but it lacks soul.

I spend the first 30 minutes of my workweek reviewing these drafts. I don’t rewrite everything. I:

*   **Add personal anecdotes:** The AI can’t remember what I had for breakfast or a specific client story from 2019. I inject those.
*   **Fix nuance:** AI often over-explains simple concepts. I trim the fat.
*   **Insert specific data:** If the AI says "many studies show," I replace it with "a 2023 study by [Source] showed X%."

This takes about 15–20 minutes per post. Because the structure is already there, I’m not starting from scratch. I’m editing, not creating.

## Step 3: SEO and Formatting Automation

I use a plugin called **RankMath** for SEO. It’s not fully automated, but it’s highly configurable.

When the draft lands in WordPress, I run a script that:

1.  **Generates meta titles and descriptions** based on the keyword.
2.  **Adds internal links** to my top 5 performing posts (using a simple keyword-to-URL mapping I maintain in Notion).
3.  **Formats headers** consistently.

I also use a tool called **Canva API** to generate featured images. I feed it the post title and a style guide, and it creates a branded image in seconds. No more hunting for stock photos.

## Step 4: Scheduling and Distribution

Once I approve the draft, I use **Buffer** to schedule the post for optimal times. But I don’t stop there.

I set up a Zapier workflow that:

*   Posts the link to my Twitter/X account.
*   Shares it to LinkedIn.
*   Sends an email to my newsletter subscribers with a snippet.

This takes about 2 minutes of my time per post. The rest is hands-off.

## The Tools I Use

*   **Notion:** For content planning and idea storage.
*   **Zapier:** To connect Notion, AI tools, and WordPress.
*   **WordPress:** My CMS.
*   **RankMath:** For SEO automation.
*   **Canva API:** For image generation.
*   **Buffer:** For social media scheduling.
*   **Custom GPT Interface:** For drafting content with my specific voice guidelines.

## The One Trade-Off: The "Uncanny Valley" of Tone

Here’s the honest limitation: **You have to be willing to let go of perfection.**

In the beginning, my automated posts felt slightly off. They were too clean, too structured, too devoid of the messy human quirks that make writing engaging. I had to train my AI tool with more examples of my writing style. I had to feed it my old posts, my email newsletters, even my social media captions.

It took three months of tweaking prompts before the AI started sounding like me. And even now, I still catch the occasional robotic phrase. But the trade-off is worth it: I can publish 3–4 high-quality posts a week instead of 1–2, and I still have energy left for strategy and community engagement.

## Why This Works for Evergreen Content

This system is perfect for evergreen topics because the core information doesn’t change. The automation handles the structure, the SEO, and the distribution. I only need to step in to add fresh anecdotes or update statistics if they become outdated.

If you’re looking to scale your content output without burning out, start small. Automate one part of your workflow at a time. Don’t try to automate everything on day one. Find the bottleneck, fix it, and then move to the next.

Content automation isn’t about replacing the writer. It’s about freeing the writer to do what they do best: think, create, and connect.
