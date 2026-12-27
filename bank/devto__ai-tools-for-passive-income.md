# AI tools for passive income

# AI Tools for Passive Income

## Content Generation with OpenAI  
I use the OpenAI API to produce niche articles. I choose a high‑search‑volume keyword, craft a prompt that includes target word count and tone, then call the API with a Python script that loops through a list of prompts. The script writes each article to a markdown file, which I publish on a static site using Hugo. I set up a Zapier workflow that triggers on new files in a Dropbox folder and automatically creates a post on WordPress, where affiliate links are inserted. A typical run generates 50 articles, each averaging 800 words, with a cost of $0.02 per word, resulting in a net profit of about $200 after API fees and hosting.

## Stock Image Creation with Stable Diffusion  
I run Stable Diffusion locally on a GPU‑enabled machine. I write a Python script that iterates over a list of prompt variations, generates 10 images per prompt, and saves them as PNG files. The script uses the `--batch_size` flag to process 50 prompts in a single command, producing 500 images per hour. I upload the images to a micro‑stock platform via its API, selecting categories that match the generated visuals. Each accepted image earns $0.10, and after a month of consistent output I have earned roughly $150 in passive revenue.

## Audio Summarization for Video Scripts  
I record short voice memos describing a topic, then feed the audio files to Whisper via the OpenAI API. The transcription returns a text file that I feed into a prompt that asks for a 60‑second script outline. I use the resulting outline to create a video in Descript, which automatically syncs subtitles and adds background music. Descript’s export function creates a YouTube Shorts‑ready MP4 file. I schedule the upload with a Make.com scenario that triggers when a new transcription file appears in a Google Drive folder. Each completed video generates approximately $3 in ad revenue, and with 20 videos produced per cycle I earn about $60.

## Pricing Arbitrage Bot  
I wrote a Python script that uses pandas to read a CSV of product prices from three e‑commerce APIs. The script calculates the price difference for identical items, flags opportunities where the margin exceeds 15 %, and sends a Telegram notification with the product link. I host the script on GitHub Actions, which runs every 6 hours. When a flagged item is purchased at the lower price and resold at the higher price, I earn a profit of roughly $5 per transaction. In a typical cycle of 100 flagged items, the net gain is about $500.

## Limitation  
The primary trade‑off is the upfront compute cost required for GPU‑intensive tasks such as image generation and model fine‑tuning. While the ongoing operational expense is modest, the initial hardware investment can be a barrier for creators with limited capital. This limitation means that passive income streams built on heavy AI workloads may take longer to become truly passive.
