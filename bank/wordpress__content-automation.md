# Content automation

# The Human in the Loop: Why I Still Edit My Automated Content

I used to think that "content automation" meant setting up a script, walking away, and coming back to a fully published, polished article. I wanted the dream of passive income through pure code. I built pipelines that scraped data, fed it into an LLM, formatted it with Markdown, and pushed it to WordPress. It was fast. It was efficient. It was also, frankly, soulless.

The first time I published a fully automated post about "Top 10 SEO Tools," it read like a Wikipedia summary written by a committee. It was accurate, but it lacked voice. It lacked the specific, gritty details that make a reader trust you. So, I changed my approach. Now, I use automation for the heavy lifting, but I keep my hands on the wheel for the soul.

Here is how I actually build content automation that feels human, step by step.

### 1. The Source: Curated Feeds, Not Raw Scraping

My automation starts with a specific RSS feed or API endpoint. I don’t just grab "news about AI." I subscribe to specific industry newsletters and technical blogs. For this workflow, I use **Feedly** to aggregate sources. I select about 15 high-quality sources in my niche.

The automation script (I use a simple Python script with the `feedparser` library) pulls the latest 5 articles from these sources every 6 hours. It doesn’t just grab the title; it pulls the full text, the author name, and the publication date.

**The Limitation:** RSS feeds can be inconsistent. Some sites wrap their content in ads or pop-ups, which the scraper might accidentally include as part of the article text. I have to build a cleanup step in my script to strip out HTML tags like `<div class="ad-container">`. If I don’t, my automated posts will have random ads in the middle of paragraphs. It’s a small technical debt, but it’s real.

### 2. The Brain: Structured Prompts, Not Open-Ended Questions

I don’t just ask the AI to "write an article." That’s where the generic AI phrasing creeps in. Instead, I feed the raw text from the RSS feed into a prompt that forces a specific structure.

My prompt looks like this:

> "You are a senior industry analyst. Read the following article text. Summarize the key points in 3 bullet points. Then, write a 300-word introduction that connects these points to a common pain point in the industry. Use a conversational, first-person tone. Avoid words like 'delve,' 'tapestry,' or 'landscape.' End with a practical question for the reader."

By constraining the AI, I get consistent output. The automation handles the summarization and the drafting. But notice the instruction: "Avoid words like 'delve'." This is crucial. Without specific negative constraints, AI tends to revert to its default, flowery style.

### 3. The Human Touch: The "One Specific Detail" Rule

This is the most important part of my process. The automated article is good, but it’s missing *my* perspective. So, before I hit publish, I add one specific, concrete detail that the AI couldn’t know.

For example, if the automated article is about a new update to a WordPress plugin, I might add: "I tested this update on my own site running PHP 8.1, and I noticed the dashboard loads 0.5 seconds slower. Here’s how I fixed it..."

This one sentence transforms the content from "generic AI summary" to "trusted expert advice." It’s a small investment of time—maybe 5 minutes per post—but it’s the difference between a post that gets ignored and one that gets shared.

### 4. The Publish: WordPress API Integration

I use the WordPress REST API to publish the content. My script sends a POST request with the title, content (in HTML format), and tags. I set the post status to "draft" initially. This gives me a safety net. If the automation fails or the content looks off, I can review it in the WordPress dashboard before publishing.

I also use a plugin called **Yoast SEO** to automatically generate meta descriptions and focus keywords based on the content. This ensures that even automated posts are optimized for search engines.

### 5. The Result: A Hybrid Workflow

The result is a content pipeline that is 80% automated and 20% human. I can produce 10 high-quality, niche-specific posts in the time it used to take me to write one. The automation handles the research, drafting, and formatting. I handle the voice, the specific details, and the final quality check.

It’s not perfect. Sometimes the AI misinterprets a technical term. Sometimes the RSS feed pulls in a duplicate article. But by keeping a human in the loop, I ensure that the content remains valuable, trustworthy, and uniquely mine.

If you’re looking to automate your content, don’t try to automate everything. Automate the boring stuff. Keep the soul.
