# Content automation

# My Content Automation System for Affiliate Sites

I run a few small affiliate sites that monetize through product reviews and comparisons. I do not write every post by hand. My automation pipeline takes a keyword list and publishes a formatted draft to WordPress without me opening the editor.

## What I automate and what I do not

I automate the blank-page part: research structure, first draft, H2 headers, and basic formatting. I do not automate fact-checking, affiliate link placement, or final publishing. Every draft sits in WordPress as a draft post until I review it.

## The tool stack I use

- **Airtable:** keyword queue with fields for target keyword, product name, affiliate program, and status.
- **Make.com:** watches the Airtable view and runs the scenario when a record moves to "To Write."
- **OpenAI API:** generates the article body from a saved prompt template.
- **WordPress REST API:** creates the draft post with title, content, categories, and tags.
- **Email:** sends me a notification when a new draft is ready for review.

## My monthly numbers

I queue 40 keywords per month across my sites. Each draft costs roughly $0.10 to $0.15 in API tokens. Building the scenario took two weekends. I spend about 90 minutes per week reviewing and scheduling drafts. Without automation, writing 40 posts at that length would take me roughly 20 to 25 hours.

## The workflow, step by step

1. I add a row to Airtable with the keyword, product name, and affiliate program. The status defaults to "To Write."
2. Make.com polls that Airtable view every hour. When it finds a new record, it triggers the scenario.
3. The scenario sends a prompt to the OpenAI API. The prompt asks for an 800-word review with an introduction, three H2 sections, a pros-and-cons list, a verdict, and a bracketed placeholder where the affiliate link goes.
4. Make.com receives the response, strips markdown that WordPress does not need, and formats the text as HTML.
5. The scenario calls the WordPress REST API to create a post with the status set to "draft." It assigns the category based on the product niche.
6. Make.com sends me an email with the post title and a link to the WordPress draft.
7. I open the draft, insert the affiliate link, verify product claims, adjust the tone, and click publish or schedule.

## The honest trade-off

The automation saves me from staring at a blank screen, but it does not remove editing work. The drafts often contain generic phrasing and occasional factual errors about product specs. I spend nearly as much time fact-checking and rewriting as I save on initial drafting. If you publish without reviewing, your site will read like every other automated affiliate site, and readers will leave without clicking.

## How I keep it sustainable

I batch keywords by product category so the tone stays consistent across a group of posts. I keep a library of prompt templates—one for product reviews, one for comparisons, one for listicles—so I am not rewriting instructions every time. I also set a hard cap of 40 posts per month per site. More than that, and the review queue becomes a bottleneck instead of a backup.

Content automation works best when it handles volume while you handle quality. The system publishes the drafts; you decide which ones deserve to go live.
