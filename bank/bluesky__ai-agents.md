# AI agents

# AI Agents Handle My Repetitive Online Work

I run a small portfolio of affiliate sites and digital products. For months, I manually checked price changes, copied form submissions into a spreadsheet, and wrote the same follow-up emails. Now I use three AI agents to do that work while I sleep.

**Agent one: price monitoring.** A headless browser agent logs into a vendor portal every six hours, extracts pricing tables, and posts changes to a private Slack channel. It costs about $12 a month in compute and has caught three unannounced price hikes that would have eaten my margin.

**Agent two: support triage.** Connected through the Gmail API, this agent reads my support inbox, sorts messages into refund, technical, or partner categories, and drafts replies using a vector store of my past responses. It handles roughly forty messages a day. I review and send. My time in the inbox dropped from ninety minutes to about eight.

**Agent three: payouts.** A workflow agent watches Stripe webhooks, verifies that commissions hit a $100 threshold, and triggers PayPal mass payouts through the API. It runs once a week and has never missed a payment in six months.

Here is how I set each one up:

1. Pick one repetitive task that follows clear rules and involves structured data.
2. Give the agent exactly three tools—no more. My browser agent gets "visit page," "extract table," and "post to Slack." Nothing else.
3. Set a hard budget cap. I limit each agent to $50 a month in API costs so a runaway loop cannot drain the account.
4. Require human approval for anything that moves money or sends email to a customer.
5. Review logs weekly and prune any step the agent failed more than twice.

The honest limitation: agents break when interfaces change. A vendor redesigned their login page and my price monitor failed for three days before I noticed. I now check agent logs every Monday, which removes some of the time savings but prevents silent failures.

If you are building this, start with read-only tasks. Never give an agent write access to your bank account or main domain until it has run in shadow mode for at least thirty days.
