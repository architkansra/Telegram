# AI agents

# AI Agents That Handle My Lead Intake

I run two AI agents to manage the front end of my online-earning funnel. The first agent monitors my contact form and inbox, pulls the sender’s website and LinkedIn profile, and scores the lead on a scale of 1 to 10 based on budget signals and industry fit. The second agent drafts a personalized reply using that research and sends it through my email relay.

Here is the exact setup I use:

1. **Trigger:** New submission hits my form.
2. **Enrichment:** The agent queries a public data API for company size and tech stack.
3. **Scoring:** A language model rates the lead and writes a one-paragraph response.
4. **Delivery:** If the score is 7 or higher, the draft goes to my outbox for my approval. If it is 6 or lower, the agent sends a standard brochure link automatically.

I cap the monthly API spend at $150. On average, the system processes about 40 inbound messages per week and saves me roughly five hours of manual sorting. The honest trade-off is nuance: the agent occasionally misreads sarcasm or complex requirements, so I still personally review any reply that mentions pricing or technical integration before it goes out.
