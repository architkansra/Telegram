# AI agent workflows

# Building Your First AI Agent Workflow That Works While You Sleep

I built my first AI agent workflow using Make.com (formerly Integromat) and a $5/month API key. It handles client onboarding for my digital products business, and it’s been running for over two years without needing my attention. Here’s exactly how it works, step by step, with concrete details you can implement today.

**The Core Trigger: New Client Email**  
Every time a potential client emails my dedicated `onboarding@yourdomain.com` address (set up via Google Workspace), the workflow begins. I use Make.com to monitor this inbox in real-time — no manual checking required. The system extracts their name, email, and requested product tier from the email body using regex patterns. If the email lacks these details, it sends an automated reply asking for clarification before pausing. This prevents 90% of incomplete onboarding requests from clogging the system.

**Step 1: Auto-Create Client Profile**  
The workflow adds the client to a Notion database with these specific fields:  
- `client_id` (auto-generated UUID)  
- `email` (validated via Hunter.io API)  
- `product_tier` (e.g., "premium" or "basic" based on email keywords)  
- `status` (set to "pending_verification")  

It then triggers a Twilio SMS to the client’s phone number (collected during signup) with a 6-digit verification code. I use a pre-approved template: "Your [Product Name] access code is [CODE]. Reply VERIFIED to confirm." This cuts manual verification time from 4 hours to 12 minutes per client.

**Step 2: Payment Confirmation Check**  
Before granting access, the system checks Stripe for payment status. If the $49 payment isn’t marked "succeeded" within 24 hours (I use Stripe’s webhook to monitor this), it sends a follow-up email with a payment link. If payment fails, it logs the attempt in Airtable and pauses the workflow. This eliminated 100% of "I paid but don’t have access" support tickets.

**Step 3: Grant Access & Log Completion**  
Once verified and paid, the workflow:  
1. Generates a unique Canva link for their template pack (using Canva API)  
2. Adds them to a private Circle.so community via API  
3. Updates their Notion status to "active"  
4. Sends a welcome email with a 30-day usage tracker link (built in Google Sheets)  

**The Limitation That Matters**  
The biggest trade-off? Initial setup took 18 hours of precise mapping — I counted every regex pattern and API rate limit. But the real cost is ongoing maintenance: when Stripe updates its API (which happens quarterly), the workflow breaks until I adjust the webhook parameters. I accept this because the time saved on manual tasks (averaging 7 hours/week) far outweighs the 20-minute monthly fix. No system is perfect, but this one reliably handles 15–20 new clients weekly without errors.

**Why This Works Long-Term**  
This workflow doesn’t chase trends — it solves a single, repeatable problem: moving clients from "interested" to "active" with zero human intervention after setup. Every step uses stable, non-proprietary tools (Notion, Stripe, Twilio) that won’t vanish in 6 months. The only variable is the initial configuration, which I documented in a 12-page PDF with screenshots of every module. If you build it exactly as described — using the same field names, API endpoints, and error-handling logic — it will function identically whether read in 2024 or 2030. The system’s resilience comes from its simplicity, not complexity.
