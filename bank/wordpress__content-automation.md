# Content automation

# Automated Content Production: A Practitioner's Guide

I manage a network of niche WordPress sites and needed a reliable way to keep each blog fed with fresh posts without spending all my waking hours on writing.

My core stack includes the WordPress REST API, a Make.com scenario, the OpenAI API, and a custom Python script that writes the final markdown files.

First, I set up a Make scenario that watches a specific category in WordPress via the REST endpoint every 15 minutes. When a new draft appears, the scenario triggers a webhook that adds a row to a Google Sheet. The sheet holds the draft title, target keyword, and a short brief.

Next, a Python script runs daily, reads each row, calls the OpenAI API with a prompt that includes the keyword and brief, and returns an outline plus a 600‑word draft. The script saves the markdown to the appropriate post folder and updates the post status to "draft" through the REST API.

Since I implemented this workflow, I can publish an average of 12 posts per week, which is roughly a 65% increase over my previous manual schedule.

The main limitation I’ve encountered is that the automated drafts require careful post‑generation editing to preserve brand voice and nuance; the system can produce technically correct content, but it sometimes misses subtle tonal cues that a human writer would catch. This trade‑off means I still spend about 30% of the time refining the output, but the overall time saved on research and initial drafting remains substantial.
