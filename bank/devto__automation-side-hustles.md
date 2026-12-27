# Automation side hustles

# How I Built a Passive Income Stream With No-Code Automation (And The One Trap That Almost Killed It)

I used to think "automation" meant writing complex Python scripts or managing a server rack in my basement. It didn’t. For me, automation became the most reliable side hustle because it required zero coding knowledge, just a logical mind and a willingness to connect digital dots.

Here is exactly how I built an automated service that generates leads for local businesses, the specific tools I use, and the one limitation that forces me to stay involved.

### The Core Idea: Lead Generation for Local Services

The niche I chose was simple: **plumbers and HVAC technicians**. These businesses have money, they need new customers, and they are terrible at digital marketing. They spend money on Google Ads but often miss the leads that come in through simple, automated follow-ups.

My service? I set up an automated system that captures leads from their website or social media ads and instantly sends them a personalized SMS and email, then adds them to a CRM. If the lead doesn’t respond in 24 hours, the system nudges them again. If they do respond, the human (the plumber) gets a notification to call.

I didn’t build the software. I connected existing tools.

### The Tech Stack (The "No-Code" Trinity)

I rely on three main platforms. This is the exact stack I use for every client:

1.  **Zapier (or Make.com):** This is the glue. Zapier is easier for beginners; Make is cheaper and more powerful for complex logic. I started with Zapier because its interface is intuitive.
2.  **Twilio:** For sending SMS messages. It’s reliable, cheap, and integrates everywhere.
3.  **Google Sheets + Gmail:** The database. I don’t use expensive CRMs for small clients. I use a Google Sheet as the backend database because it’s free, transparent, and easy to audit.

### Step-by-Step: Building the Automation

Here is the exact workflow I build for each new client. It takes me about 2 hours to set up initially.

**Step 1: Capture the Lead**
I create a simple landing page using **Carrd** or **Typeform**. When a user fills out the form ("I need a plumber"), Zapier catches the data.

**Step 2: The Instant Notification**
Zapier triggers two actions immediately:
*   **Send an SMS via Twilio:** "Hi [Name], thanks for requesting a quote. We’re reviewing your request now."
*   **Log to Google Sheets:** All data goes into a master spreadsheet. This is my "source of truth."

**Step 3: The Follow-Up Sequence**
This is where the value lies. I set up a time-delayed workflow in Zapier:
*   **Hour 1:** Send a second SMS with a link to book a call directly.
*   **Day 1:** Send an email with a PDF case study of a similar job we did.
*   **Day 3:** If no response, send a "Is this still a priority?" message.

**Step 4: Handoff to Human**
If the lead replies "Yes," Zapier sends a notification to the plumber’s phone via Telegram or Slack. The plumber calls the lead. The automation stops tracking that lead.

### The Numbers: What Does This Actually Earn?

I charge a **setup fee of $500** and a **monthly maintenance fee of $100**.

*   **Setup:** I spend 2 hours building the workflow. My hourly rate is effectively $250.
*   **Maintenance:** I spend about 30 minutes a month checking logs and ensuring the SMS credits don’t run out. My hourly rate is effectively $200.

I currently have 10 clients. That’s $1,000/month in passive income, plus $5,000 in setup fees per year if I acquire 10 new clients.

### The One Honest Limitation: The "Black Box" Problem

The biggest trap in no-code automation is that you don’t own the logic. You are renting it from Zapier or Make.

If Zapier changes its API or increases its prices, your automation breaks. I learned this the hard way when Zapier updated their trigger system, and three of my clients’ automations stopped working for 48 hours. I had to manually re-trigger them.

**The Fix:** I document every single step in a Notion page for each client. If the platform changes, I can rebuild the workflow in a day. But you must accept that you are dependent on third-party platforms. You are not building an asset; you are building a process.

### How to Start Today

1.  **Pick a niche:** Don’t try to automate for everyone. Pick plumbers, dentists, or real estate agents.
2.  **Build one workflow:** Start with a simple "New Lead → SMS → Email" sequence.
3.  **Offer it for free to one business:** Get a case study. "I increased your response rate by 40%."
4.  **Charge for it:** Once you have proof, charge the setup fee.

Automation isn’t about replacing humans. It’s about removing the friction between a customer’s problem and your solution. Do that well, and you’ll never run out of clients.
