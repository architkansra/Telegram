# AI tools for passive income

# AI Tools for Passive Income

I have built a modest stream of passive income by combining a few AI services with simple automation. The setup is straightforward, and the ongoing maintenance is low once the systems are in place.

## Content creation with OpenAI

I use the OpenAI API (gpt‑3.5‑turbo) to generate blog posts, short e‑books, and newsletters. A typical post of 800 words costs about 15 ¢ in API fees. I prompt the model with a clear outline, then let it flesh out the sections. After generation, I run a quick spell‑check and add a few personal anecdotes to keep the voice authentic.

**Steps**
1. Create an API key on the OpenAI platform.  
2. Install the `openai` Python package (`pip install openai`).  
3. Write a short prompt that includes the target keyword and desired word count.  
4. Call the API with `temperature=0.7` for a balance of creativity and consistency.  
5. Save the output to a Markdown file and schedule it with a simple cron job.

## Visual assets with Stable Diffusion

Stock images are a staple for blogs and affiliate sites. I run Stable Diffusion locally via the Automatic1111 web UI. A single 512×512 image consumes roughly 0.5 ¢ in electricity and takes under a minute on my RTX 3080. I keep a folder of prompt templates for recurring themes (e.g., “minimalist workspace”, “remote work setup”).

**Steps**
1. Download the Stable Diffusion checkpoint (e.g., `sd-v1-5.ckpt`).  
2. Install the Automatic1111 repository and run `python webui.py`.  
3. Save a text file with prompt variations for each niche.  
4. Use the “batch” feature to generate 10 images in one run.  
5. Resize and compress the outputs with `ImageMagick` before uploading.

## Affiliate site automation with WordPress and AI plugins

I run a WordPress blog that earns through affiliate links. The posts are partially auto‑generated using the “AI Writer” plugin, which leverages the OpenAI API. I set up a custom post type called “Review” and use a shortcode that pulls the product name and key features from a CSV file.

**Steps**
1. Install WordPress on a cheap VPS (≈ $5/month).  
2. Add the AI Writer plugin and configure the API endpoint.  
3. Create a CSV with product IDs, titles, and short descriptors.  
4. Write a PHP script that reads the CSV, calls the API, and inserts a formatted review post.  
5. Schedule the script to run weekly via the server’s cron.

## Video course creation with Synthesia

I produce short tutorial videos for niche software tools. Synthesia’s AI avatar generator lets me create a 5‑minute video from a script in under 10 minutes. The cost is $15 per month for unlimited video minutes.

**Steps**
1. Sign up for Synthesia and choose an avatar that matches my brand.  
2. Write a concise script (≈ 600 words).  
3. Paste the script into the Synthesia dashboard, select the avatar and background.  
4. Generate the video, then download the MP4 file.  
5. Upload the video to YouTube and embed it in a dedicated course page.

## Monetization channels

- **AdSense**: I place responsive ad units at the end of each post. The click‑through rate is modest, but the revenue is automatic.  
-
