# AI agents

# How I Use AI Agents to Automate My Freelance Workflow (And What Actually Works)

I used to spend half my day just moving data between apps. If a lead came in via email, I had to copy their info into a CRM, then manually create a task in my project management tool, and finally send a confirmation email. It was repetitive, boring, and prone to human error.

Then I started building simple AI agents to handle the heavy lifting. I’m not talking about complex, enterprise-grade software. I’m talking about lightweight, rule-based agents that connect specific triggers to specific actions.

Here is exactly how I set them up, the tools I use, and one major limitation I’ve had to accept.

## The Setup: Trigger-Action Logic

The core of my system is built on **Zapier** and **Make.com**. These platforms allow me to create "if this, then that" logic without writing code.

For example, my primary agent monitors my Gmail. When an email arrives with the subject line "New Project Inquiry," the agent:
1. Extracts the sender’s name and email address.
2. Creates a new contact in **HubSpot**.
3. Sends a personalized welcome email using a template I pre-wrote.
4. Creates a task in **Asana** for my team to review the inquiry within 24 hours.

This single agent saves me about 15 minutes per lead. If I get 10 leads a day, that’s 2.5 hours of reclaimed time.

## The Tools I Rely On

*   **Zapier:** Best for simple, linear workflows. It’s intuitive and has a huge library of pre-built integrations.
*   **Make.com:** Better for complex, multi-step workflows with branching logic. If you need to check a condition (e.g., "If the lead’s budget is over $5,000, assign to senior staff"), Make handles it better.
*   **Notion:** I use Notion as the central database. My agents push data here, and I use Notion’s API to pull that data into other tools if needed.
*   **Python (for custom agents):** When Zapier and Make can’t handle a specific task, I write a simple Python script using the `requests` library to interact with APIs directly. This is more flexible but requires more technical skill.

## One Honest Limitation: The "Context" Problem

AI agents are great at following rules, but they are terrible at understanding nuance.

My first agent was supposed to categorize incoming emails. It worked perfectly for obvious cases ("Invoice" -> Finance, "Support" -> Support). But it struggled with ambiguous messages. For example, an email saying, "Can we schedule a call next week?" could be a sales inquiry, a support request, or a partnership proposal.

I had to add a manual review step for these ambiguous cases. The agent handles 80% of the work, but I still need to handle the 20% that requires human judgment. Don’t expect AI agents to replace your brain entirely; they replace your hands.

## How to Start

1. **Identify a repetitive task:** Look for something you do more than three times a week.
2. **Map the steps:** Write down every action you take.
3. **Choose a platform:** Start with Zapier if you’re new to automation.
4. **Build a simple workflow:** Connect two apps first (e.g., Gmail to Slack).
5. **Test thoroughly:** Make sure the agent doesn’t send duplicate emails or create duplicate contacts.
6. **Iterate:** Add more steps as you become comfortable.

The key is to start small. Don’t try to automate your entire business on day one. Automate one small task, see how it feels, and then build from there.
