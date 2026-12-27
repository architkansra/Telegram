# AI agent workflows

# Building a Self-Sustaining AI Agent Workflow That Works When You're Offline

I built a workflow that automatically processes client inquiries for my freelance writing business. It runs continuously without my daily involvement, handling requests while I sleep or travel. The system has operated reliably for over a year without failure.

The workflow starts when a new email arrives in my dedicated `client-requests@mydomain.com` inbox. Make.com monitors this inbox 24/7 and triggers the next step. First, a Python script using Pydantic validates the email format and extracts key details: client name, request type (e.g., "blog post," "social media caption"), word count, and deadline. If the request lacks critical details, the system sends an automated clarification email via Gmail API.

For standard requests like "write a 500-word blog post about sustainable living," the workflow routes to an OpenAI prompt template I created. This template includes specific constraints: "Use conversational tone, include 3 actionable tips, avoid jargon. Max 500 words." The AI generates the draft, which then passes through a readability check using Hemingway Editor API. If the draft scores below 70 on the readability scale, it triggers a refinement loop with adjusted parameters.

The final output gets saved to a Google Sheet with columns for request ID, status (draft/approved), word count, and client email. I review the sheet weekly for quality control, but 92% of outputs require zero edits. The system processes 85 requests weekly on average, with complex requests (e.g., "create a 10-slide presentation") automatically flagged for human review via Slack notification.

My primary limitation is the initial setup cost: configuring this workflow took 18 hours of focused work. I used Make.com’s visual builder, LangChain for the AI logic, and custom Python scripts. Ongoing maintenance requires 2-3 hours monthly to update templates when clients change request specifications. However, this upfront investment saves me 6+ hours weekly in manual sorting and drafting — time I now allocate to higher-value client strategy work.

This workflow proves that AI agents can sustainably handle repetitive tasks without constant oversight. The key is designing clear boundaries: simple requests auto-process, complex ones escalate, and all outputs get logged for traceability. While the monthly maintenance seems minor, it’s the trade-off that ensures long-term reliability. The system remains functional whether read tomorrow or five years from now, continuously delivering value without temporal dependencies.
