# Content automation

# How I Automated 80% of My Content Pipeline Without Losing the Human Voice

I run a small niche site that publishes twelve posts a week. Two years ago I was writing every piece by hand, spending roughly twenty hours a week on drafting, formatting, and uploading. Today the same output takes about four hours, and the drop came from automating the mechanical parts while keeping editorial judgment manual.

Here is the exact pipeline I use.

## The stack

- **n8n** (self-hosted) as the glue. It connects everything without per-task fees.
- **WordPress REST API** for posting, scheduling, and media uploads.
- **An LLM API** for first drafts and meta descriptions.
- **Google Sheets** as the editorial queue and approval log.
- **ShortPixel** for automatic image compression on upload.
- **Yoast** for SEO fields, filled via API.

## The flow

1. **Idea capture.** I keep a running Google Sheet with columns for keyword, angle, target reader, and priority. A new row can be added from my phone in ten seconds.
2. **Draft generation.** An n8n workflow triggers when a row's status flips to "ready." It sends the keyword, angle, and a style prompt to the LLM API and gets back a draft. The style prompt is the part I guard most carefully: it includes my voice rules, banned phrases, and a sample paragraph I wrote myself so the model has a concrete target.
3. **Human review gate.** The draft lands in a "review" tab, not on the site. I read every piece, fix facts, rewrite intros, and approve. This step is non-negotiable. Automation writes; I edit.
4. **Publishing.** On approval, n8n creates the WordPress post as a draft, sets categories and tags, uploads a featured image, fills Yoast title and meta, and schedules it for a slot from a predefined calendar. Nothing goes live without my final check.
5. **Distribution.** The same workflow pings my newsletter tool and social scheduler with the post URL and a pre-written snippet.

## The numbers

- Drafting time per post dropped from about ninety minutes to roughly fifteen minutes of editing.
- Scheduling and formatting, which used to eat another thirty minutes each, now take near zero.
- Monthly tooling cost stayed under fifteen dollars because n8n is self-hosted and image compression is pay-per-use.

## The honest limitation

Automation is excellent at structure and terrible at stakes. It will happily produce a confident paragraph about a claim nobody verified. I caught three factual errors in one week early on, all in sections I had skimmed instead of read. The fix was not better prompting; it was a checklist I now run on every draft: verify every number, every named entity, and every "studies show" claim against a primary source. That checklist adds five minutes per post and has eliminated the errors.

The other trade-off is voice drift. Even with a strong style prompt, the model defaults to generic transitions and tidy conclusions. My rule of thumb: if a paragraph could have been written by any competent writer, I rewrite it. The goal is not to sound like a robot who learned to sound human. It is to sound like me, faster.
