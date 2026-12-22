# Automation side hustles

# Automation Side Hustles: Selling Small Workflows That Save People an Hour a Day

I make money by automating the boring parts of other people’s businesses. Not full software products. Small workflows: a form that creates a client record, sends a welcome email, generates an invoice, and drops a task into a project board. The kind of thing that takes a human 15 minutes and causes two mistakes a week.

My first paid automation was simple. A consultant had a Typeform intake form, a Google Sheet tracker, and a manual follow-up email. I connected them so each submission created a row, tagged the lead by service type, sent a templated email from Gmail, and created a task in Trello. It took me about six hours to build and test. I charged $450 for setup and $60 per month for monitoring and small changes. That client stayed for two years.

That is the shape of this side hustle: low drama, recurring revenue, and a lot of listening.

## The Offer That Actually Sells

People do not buy “automation.” They buy “fewer dropped balls.” I frame every pitch around one measurable annoyance.

Good pitches I have used:

- “Every new lead gets a row, a task, and a follow-up email within five minutes.”
- “When a payment clears in Stripe, the client portal unlocks and accounting gets a tagged row.”
- “When someone books through Calendly, the CRM updates, the Zoom link is sent, and the prep checklist appears.”

Bad pitches sound like: “I can automate your business.” Too vague. Too scary. Too much trust required.

I started by offering a fixed-scope “workflow audit” for $150. In that call, I ask for one process, its trigger, its desired output, and the tools already in use. Then I quote setup work between $300 and $1,500 depending on branches, data cleanup, and edge cases. Monthly support is $50 to $200. The sweet spot for a beginner is $400-$800 setup plus $75 monthly.

## Tools I Actually Use

I am tool-agnostic, but I have a default stack that keeps builds fast:

- **Make** or **Zapier** for glue. Make is cheaper and more visual for branching; Zapier is easier for clients who want to poke around.
- **Airtable** for lightweight databases with views and forms.
- **Google Sheets** when the client already lives there and refuses to move.
- **Stripe** for payment triggers.
- **Calendly** for booking triggers.
- **Gmail / Google Workspace** for email actions.
- **Python + requests** for one-off API cleanup or custom logic that no-code tools make painful.
- **Loom** for handoff videos.
- **Notion** for documentation.

I do not recommend building custom web apps for a first side hustle. A working Zap is usually enough. If a client needs a dashboard, Airtable plus a simple view beats a React app.

## A Concrete Build: Lead Intake to Invoice

Here is a workflow I have rebuilt in different niches. It is a good beginner project because the logic is clear and the value is obvious.

1. Trigger: new Typeform submission.
2. Filter: only continue if “service type” is not empty.
3. Action: create or update a row in Airtable “Leads” table.
4. Action: create a task in Trello or Asana with due date seven days out.
5. Action: send an email from a template with the lead’s first name and service type.
6. Branch: if the lead selected “premium,” send a Slack message to the owner.
7. Delay: wait two days.
8. Action: if no status change in Airtable, send a follow-up email.
9. Action: when status becomes “won,” create a Stripe invoice from a template.
10. Action: email the invoice link and update Airtable with invoice ID.

I test this with three fake submissions before touching the client’s real inbox. One with normal data, one with a missing optional field, and one with an unusual character in the name. Then I have the client submit one real test and watch it together.

## Finding Clients Without Feeling Gross

I do not cold DM “I can automate your business.” I look for businesses with obvious manual repetition: photographers with booking forms, tutors with scheduling, consultants with intake, small agencies with client onboarding.

My simple outreach:

> I noticed your inquiry form and booking process are separate. I build small automations that connect tools like Typeform, Calendly, Airtable, and Gmail. For one client, I reduced lead follow-up from manual copying to a five-minute setup. Would you be open to a 20-minute audit of one process? I charge $150 for the audit and credit it toward setup if we move forward.

That message works because it names tools, offers a small next step, and does not pretend to transform the whole company.

Local service businesses are underrated. A plumber with a Google Form, a spreadsheet, and text reminders is a great first client. The money is smaller, but the gratitude is huge, and referrals are real.

## Pricing and Scope Control

Scope creep kills this side hustle. A client says, “While you’re in there, can you also…” and suddenly you are rebuilding their entire ops stack for $400.

I prevent that with three rules:

1
