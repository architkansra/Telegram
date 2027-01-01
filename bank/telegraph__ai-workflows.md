# AI workflows

# Building AI Workflows That Actually Save You Time

I used to spend half my workday just moving data between apps. I’d copy a lead from a CRM, paste it into an email draft, check the spelling, and then manually trigger a follow-up sequence. It was tedious, repetitive, and prone to human error. If I missed a step, the lead went cold.

The shift to AI workflows didn’t happen because I bought a fancy new tool. It happened because I stopped treating AI as a chatbot and started treating it as a worker.

Here is exactly how I built my core AI workflow, the specific tools I use, and the one trade-off you need to accept to make it work.

## The Core Concept: Orchestration Over Generation

Most people think of AI workflows as "Ask AI to write this." That’s a task, not a workflow. A workflow is a chain of events where AI performs specific actions based on triggers.

My workflow has three stages: **Trigger**, **Process**, and **Action**.

1.  **Trigger:** A new lead enters my system (via a form, email, or API).
2.  **Process:** AI analyzes the lead’s intent, scores their priority, and drafts a personalized response.
3.  **Action:** The response is sent, or a task is created in my project management tool.

## The Tools I Use

I don’t use one massive platform. I use a stack of specialized tools connected by automation.

*   **The Trigger:** I use **Zapier** or **Make** (formerly Integromat). These are the glue. They watch for events in other apps. I chose Zapier because its interface is intuitive and it handles error logging well, which is crucial when things go wrong.
*   **The Brain:** I use **OpenAI’s GPT-4o** via API. I don’t just use the chat interface. I use the API to send context and receive structured data (JSON). This allows me to programmatically extract specific fields like "Lead Score" or "Sentiment" from unstructured text.
*   **The Memory:** I use **Notion** as my central database. When AI processes a lead, it doesn’t just send an email; it creates a record in Notion with tags, notes, and the AI’s analysis. This creates a searchable history of every interaction.
*   **The Action:** I use **SendGrid** for email delivery. It’s reliable, has good deliverability, and integrates easily with Zapier.

## Step-by-Step: Building the Workflow

Here is the exact sequence I set up. You can replicate this with any similar tools.

### Step 1: Define the Trigger
I set up a Zapier trigger to watch for new entries in my contact form. When a new form is submitted, Zapier captures the data: Name, Email, Company, and the message they sent.

### Step 2: Send Data to AI
I add an "AI Action" step in Zapier. I send the user’s message to GPT-4o with a specific prompt. The prompt isn’t just "Analyze this." It’s structured:

> "You are a sales assistant. Analyze the following message from a potential client. Return a JSON object with these keys: 'intent' (buying, info, or support), 'urgency' (high, medium, low), and 'suggested_response' (a 2-sentence personalized reply). Do not add any extra text."

This structure is critical. By asking for JSON, I can programmatically read the "urgency" field later.

### Step 3: Conditional Logic
This is where most workflows fail. I add a filter in Zapier. If the AI returns "urgency: high," I trigger a different path than if it returns "urgency: low."

*   **High Urgency:** Zapier creates a task in **Asana** for me to call the lead within 1 hour. It also sends me a Slack notification.
*   **Medium/Low Urgency:** Zapier drafts an email using the `suggested_response` from the AI and sends it via SendGrid. It also creates a record in **Notion** with the AI’s analysis.

### Step 4: Human-in-the-Loop (The Critical Step)
I don’t let AI send every email automatically. I set up a workflow where AI drafts the email, but it sits in my **Gmail** draft folder. I review it, make one tweak if needed, and hit send. This ensures quality control while still saving me 90% of the writing time.

## The One Honest Limitation

The biggest trade-off with AI workflows is **context window fatigue**.

AI models don’t "remember" everything forever. If your workflow involves feeding it long documents or multiple rounds of conversation, it can lose track of earlier details. In my workflow, I solved this by keeping the AI’s role narrow. It doesn’t manage the entire customer journey. It only analyzes the initial message. For long-term relationship management, I rely on the human (me) and the CRM (Notion/HubSpot) to hold the context.

If you try to make AI manage the entire customer lifecycle from start to finish, it will hallucinate details or forget previous interactions. Keep the AI’s scope small and specific. Let it be the specialist, not the general manager.

## Why This Works

This workflow saved me about 10 hours a week. I no longer spend time sorting leads or drafting generic responses. I spend my time reviewing high-priority leads and building relationships.

The key isn’t the AI. It’s the structure. By breaking the process into small, automated steps, I created a system that scales without requiring more of my time.

Start small. Pick one repetitive task. Automate the trigger, add AI for analysis, and keep a human in the loop for the final action. Once that works, expand to the next task.
