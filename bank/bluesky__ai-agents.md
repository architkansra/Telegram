# AI agents

# How I Use AI Agents to Run Hands-Off Online Earnings

I run a small automated earning setup that relies on AI agents to handle repetitive tasks across freelance job boards and lead-gen sites. Here is the exact stack I use and the numbers I see.

**Step 1: Scan for work.**  
I built an agent using Browser Use and LangChain to watch three job boards for keywords I care about. It logs in, scans new listings every 30 minutes, and flags anything matching my rate floor of $60 per hour.

**Step 2: Draft proposals.**  
When it finds a match, a second agent drafts a proposal using a template I keep in Notion. It pulls the client’s stated budget, inserts my standard two-paragraph intro, and saves the draft to a Google Doc. I spend about five minutes reviewing it before sending.

**Step 3: Follow up automatically.**  
A third agent handles follow-up. If a client replies but does not book within two days, it sends a polite nudge with my Calendly link attached.

**The numbers.**  
My agents run about 40 job scans per day across the boards I monitor. I typically send 8 to 12 proposals per week from those scans. My conversion rate from proposal to paid project sits around 12 percent. The system nets me roughly $900 to $1,400 per month after I subtract tool costs.

**The honest trade-off.**  
The biggest weakness is fragility. If a job board changes its login flow or hides listings behind a new CAPTCHA, the agent breaks and I have to spend an hour or two fixing selectors before it runs again. Automation saves time, but it is not truly set-and-forget.
