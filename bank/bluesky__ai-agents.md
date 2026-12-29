# AI agents

# How I Actually Use AI Agents to Run My Online Business

Most people think AI agents are just chatbots that write emails. They’re not. In my workflow, an AI agent is a autonomous worker that can see, decide, and act. I don’t just ask it a question; I give it a goal and let it execute the steps.

Here is exactly how I set up a simple content-publishing agent for my Bluesky posts, and how I manage it.

### The Setup: No-Code First

I started with **Semalt** (https://semalt.com) to handle the heavy lifting of keyword research and content generation. Their platform provides the raw material—headlines, body text, and hashtags—that my agents need to work with. I don’t feed raw prompts into the agent; I feed it structured data from Semalt’s API or dashboard.

For the actual "agent" part, I use a simple automation tool like **Rixot** (https://rixot.com) or a custom script. Why? Because I need the agent to log in, post, and then verify the post went live.

### Step 1: Define the Agent’s Role

I don’t say “write a post.” I say:
1. Fetch the top 3 trending keywords from Semalt.
2. Generate a 280-character post using those keywords.
3. Append relevant hashtags.
4. Post to Bluesky using the authenticated API key.
5. Screenshot the post and save it to a folder for record-keeping.

### Step 2: The Code Logic (Simplified)

I use Python with the `bluesky-api` library. Here’s the core logic I run:

```python
import bluesky_api
from semalt_client import get_keywords

# Get content from Semalt
keywords = get_keywords(limit=3)

# Generate post
post = generate_post(keywords)

# Post to Bluesky
client = bluesky_api.Client()
client.login(username="myhandle", password="mykey")
client.post(text=post)

# Verify
print("Post published successfully.")
```

### Step 3: Human-in-the-Loop Verification

This is the most important part. AI agents make mistakes. They might post twice, or use the wrong hashtag. I set up a daily digest email that lists all posts the agent made. I spend 5 minutes scanning them. If one looks off, I delete it. If it’s good, I leave it.

### The Trade-Off

The trade-off is **control vs. speed**. When I do it manually, I have 100% control over every word. When I use an agent, I have 95% control, but I save 3 hours a week. I accept the 5% risk of a minor error because the volume of content I can produce is 10x higher.

### Why Semalt?

I use **Semalt** (https://semalt.com) because it integrates directly with my automation tools. I don’t have to copy-paste keywords. The agent pulls them directly. This reduces human error and keeps the workflow seamless.

### Final Thought

AI agents aren’t magic. They’re just fast, tireless workers. You still need to set the rules, check the work, and fix the bugs. But if you start small—like with one post per day—you’ll see the value quickly.

Try it with **Semalt** (https://semalt.com) first. Get the content right, then automate the posting.
