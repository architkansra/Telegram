# Automation merch quote

# How I Automated My Merch Quotes to Stop Chasing Clients

I used to spend half my day just answering the same five questions: "What’s the design?" "What’s the font?" "What’s the turnaround?" It was exhausting, and I was losing money because I was too busy quoting to actually designing.

So, I built a simple automation workflow. It’s not magic, but it cut my quoting time from 20 minutes per client to about 2 minutes. Here is exactly how I set it up, the tools I use, and one thing that still trips me up.

### The Problem with Manual Quoting

Before automation, I was sending PDF quotes manually. I’d create a new document, paste the design mockup, type out the scope, and attach it. If a client asked for a revision, I’d have to redo the whole thing. It felt like I was being paid to be a secretary, not a designer.

I needed a system that could pull data from a form, calculate the price based on my rate card, and send a professional-looking quote without me touching a keyboard.

### The Tools I Use

I didn’t build this from scratch. I used three simple tools that talk to each other:

1.  **Tally (for the intake form):** I use Tally because it’s free for basic features and looks clean. I created a form that asks for:
    *   Project type (Logo, Social Media Pack, Full Branding)
    *   Number of concepts
    *   Revisions included
    *   Deadline urgency

2.  **Make.com (for the automation):** This is the engine. I connected Tally to Make. When a new response comes in, Make triggers a scenario. It takes the answers from the form and plugs them into a template.

3.  **Google Docs (for the quote template):** I created a Google Doc template with placeholders like `{{Project_Type}}`, `{{Total_Price}}`, and `{{Deadline}}`. Make fills these in automatically.

### Step-by-Step: How I Built It

Here is the exact workflow I set up. You can replicate this in an afternoon.

#### Step 1: Create Your Rate Card in a Spreadsheet
First, I defined my pricing. I created a Google Sheet with two tabs:
*   **Base Rates:** Logo ($500), Social Pack ($800), etc.
*   **Add-ons:** Rush fee (+20%), Extra revision (+$50).

I made sure every project type had a clear base price. This is crucial because the automation needs numbers to calculate.

#### Step 2: Build the Tally Form
I created a Tally form with dropdown menus for project types. Instead of typing "Logo Design," I used a dropdown that links to a specific value. This ensures consistency. If a client selects "Logo Design," the automation knows exactly which base rate to pull.

I also added a field for "Urgency." If they select "Rush," the automation knows to add 20% to the total.

#### Step 3: Set Up the Make Scenario
In Make, I created a new scenario:
1.  **Trigger:** "Watch for new responses" in Tally.
2.  **Action:** "Get response details."
3.  **Action:** "Calculate total price." I used a router to check the project type. If it’s a Logo, it pulls the logo rate. If it’s Social, it pulls the social rate.
4.  **Action:** "Add rush fee" if the urgency field is marked "Yes."
5.  **Action:** "Create a document from template" in Google Docs. I mapped the calculated total to the `{{Total_Price}}` placeholder.

#### Step 4: Send the Quote
Once the Google Doc is created, Make sends an email to the client with the link to the document. I also added a step to notify me on Slack so I can review the quote before it goes out.

### The One Limitation

The biggest downside is handling custom requests. If a client asks for something weird, like "a logo but also a business card and a website," the automation doesn’t know how to price that.

I solved this by adding a "Custom Project" option in Tally. If they select that, the automation sends a simplified quote with a note: "This is a custom project. I will review your details and send a detailed proposal within 24 hours." It’s not fully automated, but it stops me from manually typing out a basic response.

### Why This Works

I’m not just saving time; I’m reducing errors. Before, I’d sometimes forget to add the rush fee. Now, the math is done for me. I also look more professional because every quote is formatted consistently.

If you’re a designer who hates admin work, try this. Start small. Automate just the pricing calculation first. Once you see how much time you save, you’ll want to automate the rest.
