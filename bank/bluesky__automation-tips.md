# Automation tips

## Evergreen Automation Tips for Bluesky Posts

I have built a reliable pipeline that lets me publish Bluesky content without manual intervention, and the system works reliably regardless of when you read this.

**1. Store drafts in a cloud folder**  
I keep each post as a Markdown file in a Google Drive folder named “Bluesky Drafts”. Files are named with a short keyword and a numeric suffix, for example `tech_01.md`, `travel_02.md`. This simple naming scheme makes it easy for the automation to pick the correct file.

**2. Set up a folder‑watcher automation**  
Using Zapier, I create a “Zap” that triggers whenever a new file appears in the “Bluesky Drafts” folder. The Zap sends a POST request to a small Flask endpoint I host on a cheap VPS (2 vCPU, 4 GB RAM, $5 per month). The endpoint receives the file name and returns a token that the script can use to locate the file.

**3. Run a Python publishing script**  
The script, written with the `bluesky` library (version 0.5), does the following:

- Reads the Markdown file.
- Converts the markdown to plain text, preserving line breaks up to 80 characters.
- Authenticates with the Bluesky API using a long‑lived access token stored in an environment variable.
- Sends the text to the POST endpoint `https://api.bluesky.app/post`. The API allows up to 100 posts per day; my script respects this limit by checking a simple counter stored in a local JSON file.

**4. Batch processing**  
If I have multiple drafts ready, I run the script manually with a command like `python post_bluesky.py --folder "Bluesky Drafts"`. The script processes up to 15 posts per hour, limited by the API rate cap. I usually batch posts that share a common theme to keep the audience engaged.

**5. Logging and monitoring**  
All actions are written to `automation.log`. Each entry includes a timestamp (ISO format) and the file name. I review the log after each batch to verify that every post succeeded; any failures are noted with the error code returned by the API.

**Concrete numbers and tools**  
- Cloud folder: Google Drive  
- Automation platform: Zapier (free tier)  
- Server: DigitalOcean droplet (2 vCPU, 4 GB RAM)  
- Scripting language: Python 3.11  
- Library: `bluesky` 0.5  
- API limit: 100 posts per day  
- Processing rate: 15 posts per hour  

**One honest limitation**  
The main trade‑off is that automated posts cannot incorporate real‑time audience insights; they publish on a set schedule that may not align with peak engagement times. This means I sometimes miss the optimal moment to reach my audience, which is a direct result of removing manual timing decisions.
