# AI agents

# How I Use AI Agents to Handle Online Earning Tasks

I built my first AI agent because I was spending two hours every day copying the same affiliate links into comment sections and direct messages. Now I let agents handle the repetitive parts while I focus on the offers that actually convert.

Here is the setup I run:

**Tools**
- n8n for workflow automation
- OpenAI API (GPT-4o mini for cost control) for decision-making
- Serper API for web search when the agent needs context
- HTTP request nodes to post to Bluesky and other platforms

**The workflow**
1. The agent watches a search query or RSS feed for people asking about a problem my product solves.
2. It reads the post, checks if it matches my criteria, and drafts a short reply using a template I wrote.
3. If the confidence score is above 0.85, it posts automatically. If not, it flags the draft in a Notion database for my review.
4. A separate agent follows up three days later with a reminder if there was no response.

**Numbers**
- I run three agents across different niches.
- API costs average $18 per month.
- The system generates roughly 50 to 70 qualified conversations per month.
- I spend about 30 minutes per week reviewing flagged drafts and adjusting templates.

**The trade-off**
Agents occasionally misread tone and post a pitch that sounds too aggressive. Because of that, I never let an agent send direct messages without human approval, and I keep my public-reply confidence threshold high enough to catch most errors before they go live.
