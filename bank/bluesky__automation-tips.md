# Automation tips

# Automate Client Intake Without Sounding Like a Bot

I use a three-step automation to handle new client inquiries. It saves me about five hours a week and keeps first-response times under four hours.

**Step 1: The intake form.**  
I use Tally (free tier) instead of a generic contact form. It captures name, email, budget, timeline, and one paragraph about the project. When someone submits, it triggers a webhook.

**Step 2: Routing.**  
I send that data through Make to a Google Sheet. The sheet flags inquiries over $2,000 as "priority" and everything else as "standard." Priority inquiries go straight to my inbox for a personal reply. Standard inquiries get an automated email.

**Step 3: The automated email.**  
I wrote one template in Gmail that thanks them, links to my calendar, and sets expectations: "I reply to all inquiries within two business days." Make sends it immediately after submission. If they book a call, the sheet updates and a second automation adds them to my CRM.

**The trade-off:** Automation handles the logistics, but it cannot replace the discovery call. I still spend thirty minutes on every qualified lead before sending a proposal, because clients can tell when the conversation is canned.
