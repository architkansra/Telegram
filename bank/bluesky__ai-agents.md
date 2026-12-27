# AI agents

# How I Built a Reliable Email Triage AI Agent

I've been using an AI agent for email triage for over two years now, and it's become my most reliable workflow. Here's how I set it up:

First, I connected my Gmail account to Make (the automation platform). I created five distinct modules to categorize incoming messages:
- Module 1: "Client Requests" (triggers when subject contains "proposal" or "contract")
- Module 2: "Team Updates" (flags emails with "standup" or "status" in body)
- Module 3: "Invoice Processing" (routes to Finance team when "invoice" or "payment" appears)
- Module 4: "Internal Queries" (tags emails from colleagues with "question" or "help")
- Module 5: "Urgent Flag" (escalates messages with "ASAP" or "deadline" in subject)

I configured each module to automatically sort emails into labeled folders in Gmail. This handles 150+ emails per day without manual sorting. I set custom reply templates for common responses, reducing my daily email time by 2 hours. The system runs 24/7 with zero intervention for 95% of messages.

The biggest trade-off is that I must review the "Urgent Flag" folder manually every morning. The agent sometimes misclassifies time-sensitive emails as non-urgent, requiring me to adjust its rules weekly. I've added 12 custom keywords to improve accuracy, but context remains imperfect - like when "ASAP" refers to a non-critical task. Despite this, the system saves me 100+ hours monthly, making the manual review worthwhile.
