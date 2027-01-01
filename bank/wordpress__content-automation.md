# Content automation

# Content Automation That Stands the Test of Time

I’ve spent years running WordPress sites that need to stay useful months or even years after publication, without me logging in every day to write or format. The goal was a system that runs on autopilot while still feeling like a real publisher, not a spam farm. Here’s what actually works for evergreen content automation.

### The Core Workflow I Use

1. **Topic research without trends** – I pick subjects that answer permanent questions (“how to start a compost bin,” “basic WordPress security settings”). I keep a running list of 50+ evergreen angles so the pipeline never dries up.

2. **Draft generation with a fixed prompt set** – I use a combination of a structured outline prompt and a local LLM setup. The prompt always asks for: H1, three H2s with concrete takeaways, a brief intro, and a “next steps” section. I never let the model choose its own structure; I give it the skeleton every time.

3. **WordPress integration via API** – I’ve built a small PHP script that pushes the generated markdown to a custom post type using the WordPress REST API. The script sets the status to “draft,” adds a featured image from Unsplash (via API, no manual upload), and tags the post with three evergreen categories. I run this script on a schedule through a cheap VPS cron job – about one post every 48 hours.

4. **Internal linking that stays useful** – Instead of random links, I maintain a CSV of “ pillar pages” and their related sub-posts. The script automatically inserts one contextual link into the new post’s content, pointing to a higher-authority page on the same domain. This keeps the site architecture tight without manual effort.

5. **Quality gate – human review once per week** – I set aside one evening a week to skim the last three auto-published posts. I fix any tone drift, add a personal anecdote if needed, and update any broken links. This single weekly check keeps the output at a standard I’m comfortable with.

### Concrete Numbers From My Setup

- **Output:** ~150 posts per year with ~3 minutes of active time per post after the initial setup.
- **Cost:** $15/month for the VPS, free tools for LLM (running on a local machine with 8GB RAM), free Unsplash API for images.
- **Time to first draft:** Under 2 minutes per post from topic idea to markdown-ready text.
- **Internal links added per post:** 1, pointing to a pre-vetted pillar page.

### The One Honest Trade-Off

The system runs smoothly, but it isn’t magic. Because the content is generated from a fixed prompt structure, the voice can start to feel formulaic after dozens of posts. I’ve found that the weekly human review slot is non-negotiable if I want the site to retain a distinctive voice rather than sounding like a content farm. The trade-off is that I give up complete “set it and forget it” hands-off operation for a small, consistent time investment each week.

If you’re looking to automate WordPress content without chasing every new plugin or AI model that pops up, this grounded approach has held up for me across multiple site migrations and theme changes. The key is fixing the structure once, then letting the repeatable parts do the heavy lifting.
