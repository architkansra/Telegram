# AI agent workflows

# Building AI Agent Workflows: A Practitioner's Guide

Last month I spent four weeks automating my client onboarding process with a team of specialized AI agents. What started as a simple email triage system evolved into a full workflow orchestration that handles everything from initial contact to contract signing. Here's how I built it, what worked, and where I hit walls.

## The Core Architecture

My workflow relies on three distinct agent types working in sequence:

**1. The Classifier Agent**
I built this using OpenAI's function calling with a custom prompt that routes incoming messages based on tone, urgency, and content type. For emails, it uses regex patterns combined with sentiment analysis to identify keywords like "urgent," "contract," or "question." The agent outputs a JSON structure that downstream agents consume.

**2. The Data Extraction Agent**
This agent uses structured prompt engineering to pull specific information from unstructured text. I trained it on 200 sample client emails to recognize common patterns around company names, project scopes, and budget ranges. It writes extracted data to a Google Sheet via the Sheets API using pre-configured credentials.

**3. The Action Coordinator Agent**
This agent reads from the sheet every hour and triggers appropriate actions—sending welcome emails, creating Trello cards for follow-up tasks, or escalating to human review when confidence scores drop below 80%.

## Setting Up the Orchestration Layer

I orchestrate these agents using n8n, an open-source workflow automation tool that runs locally on my server. I chose n8n over Zapier because it gives me direct control over webhook endpoints and allows custom JavaScript execution between steps.

The workflow runs like this:
- Incoming email triggers a webhook in n8n
- n8n passes the email body to the classifier agent via HTTP POST
- Classifier returns a routing decision
- Based on that decision, n8n calls the appropriate extraction functions
- Extracted data gets written to persistent storage
- Coordinator agent checks storage and triggers next actions

Here's a simplified version of the n8n JSON workflow configuration:

```json
{
  "name": "Client Onboarding Pipeline",
  "nodes": [
    {
      "type": "webhook",
      "parameters": {
        "path": "client-email"
      }
    },
    {
      "type": "httpRequest",
      "parameters": {
        "url": "https://api.openai.com/v1/chat/completions",
        "method": "POST",
        "headers": {
          "Authorization": "Bearer {{ $env.OPENAI_API_KEY }}"
        },
        "body": {
          "model": "gpt-4",
          "messages": [
            {
              "role": "system",
              "content": "Classify this client email..."
            },
            {
              "role": "user",
              "content": "{{ $json.email_body }}"
            }
          ]
        }
      }
    }
  ]
}
```

## Real-World Implementation Details

The classifier agent uses temperature=0 for deterministic responses when routing is clear, but bumps to 0.3 when confidence is low to allow for creative problem-solving. I log every classification decision with a timestamp and confidence score to a separate analytics sheet.

For the extraction agent, I implemented a two-pass system. The first pass attempts standard extraction. If required fields are missing, it triggers a second prompt asking for clarification on specific points. This reduces manual intervention from roughly 30% to 8% of cases.

The coordinator agent maintains a state machine in Notion using their API. Each client record has a status property that tracks progression through the funnel. When status changes to "Contract Sent," the agent automatically schedules follow-up reminders at 3 and 7 days.

## Integration Points and APIs

Key integrations I rely on:
- Gmail API for reading and sending emails
- Google Sheets API for data persistence
- Trello API for task management
- Notion API for CRM tracking
- Twilio for SMS notifications when urgent matters arise
- Calendly API to schedule initial calls based on availability

Authentication uses service accounts for Google services and OAuth2 for others. I store all API keys in n8n's environment variables rather than hardcoding them.

## Common Pitfalls and Solutions

**Rate Limiting**: OpenAI's default rate limits nearly broke my workflow during launch week. The fix was implementing exponential backoff in n8n's HTTP request node and queuing requests through Redis.

**Agent Hallucination**: Early versions of my extraction agent would invent project details not present in emails. I solved this by requiring the agent to cite specific sentence locations in its output and rejecting extractions without clear source references.

**Workflow Drift**: As I added features, the workflow became harder to debug. I now version-control my n8n exports and maintain a separate testing environment that mirrors production but uses dummy data.

## Monitoring and Maintenance

I built a dashboard that pulls metrics from each agent's activity logs. Key indicators include:
- Classification accuracy (measured against manual reviews)
- Average processing time per email
- Human intervention rate
- API error frequencies

The dashboard lives in Metabase and refreshes every 15 minutes. I get email alerts when accuracy drops below 90% or when processing times exceed 30 seconds.

## Limitations and Trade-offs

My biggest limitation is handling edge cases. Complex email threads with multiple participants or unusual formatting still require human review. I estimate these workflows handle about 85% of incoming client communications automatically, which means I'm still reviewing roughly 15% manually—that's better than the 100% I was handling before, but it's not full automation.

Another trade-off is cost. Running GPT-4 for classification and extraction burns through tokens quickly. I'm spending about $200/month on API calls, which pays for itself in saved time but isn't free.

## Getting Started Checklist

1. Map your manual process into discrete decision points
2. Identify where human judgment is actually required vs. where rules suffice
3. Start with one agent handling a single task end-to-end
4. Add monitoring before scaling to multiple agents
5. Version control all workflow configurations
6. Build rollback procedures for when automation fails

The key insight from building this system: start simple and add complexity only when you need it. My first version used just the classifier agent to sort emails into folders. The full pipeline emerged gradually as I identified bottlenecks in my actual work.
