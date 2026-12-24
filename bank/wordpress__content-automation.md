# Content automation

# The Content Automation Workflow That Actually Saved Me Time (And Where It Broke)

I spent three years publishing two blog posts a week by hand before I admitted I was doing it wrong. Not the writing — the assembly. Finding images, formatting, scheduling, cross-posting to two social platforms, updating internal links. Each post ate about 90 minutes of work that had nothing to do with the actual words.

So I built a pipeline. Here is exactly what I run now, what it costs, and the one place it still falls apart.

## The stack

I write in Google Docs using a template with H2/H3 styles mapped to my CMS. When a draft hits "ready," a Zapier trigger fires on a document label change. The doc moves to a shared drive folder, and a Python script (running on a $5/month DigitalOcean droplet) pulls it via the Google Drive API, converts markdown to HTML, and pushes it to WordPress through the REST API.

Images are the part people overcomplicate. I keep a folder of 400+ evergreen stock photos tagged by category. The script selects one based on the post's primary tag, resizes it to 1200x630, and sets it as featured image. No AI image generation, no per-post hunting. It looks slightly generic sometimes, but it is consistent, and consistency beats cleverness at volume.

Scheduling: WordPress native scheduling handles publish timing. A second Zap fires 30 minutes after publish to push the title, excerpt, and URL to a Buffer queue for Twitter/X and LinkedIn. I do not auto-post to Instagram or Facebook because the image ratios break and I would rather skip those than ship cropped junk.

## The numbers

Setup took about 14 hours across two weekends. Ongoing maintenance is roughly 45 minutes a month — mostly clearing failed Zaps and re-tagging images. My per-post assembly time dropped from 90 minutes to about 8. That is the honest win: not zero, but an order of magnitude.

Costs: Buffer Essentials at $6/month, Zapier Starter at $20/month, DigitalOcean droplet at $5/month. The Google Workspace and WordPress hosting I already had. So roughly $31/month in new spend to save about 30 hours a month of mechanical work. The math is not subtle.

## Where it still breaks

Here is the limitation I promised: this pipeline is great at moving content and terrible at judging it. It cannot tell whether a post is actually good. I have shipped drafts that were half-formed because the label said "ready" and the system trusted me. The automation removed friction, which means it also removed the natural pause where I used to re-read and catch problems.

My fix is deliberately low-tech: every Friday I read the week's published posts as if I were a stranger. If something is weak, I edit or unpublish. The system handles distribution; judgment stays human. That division of labor is the part I would not automate even if I could.

## If you are starting

Do not build all of this at once. Automate one step — image resizing, or social posting, or doc-to-CMS conversion — and live with it for a month. Each layer you add multiplies the failure surface, and debugging a six-step Zap chain at midnight is a special kind of misery. Start with the step that costs you the most time per post, automate only that, and earn the right to add the next one.

The goal was never zero human involvement. It was getting my time back for the work only I can do.
