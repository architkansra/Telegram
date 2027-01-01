# AI workflows

# How I Built an AI Workflow That Actually Saves Me Hours Every Week

I used to spend my evenings manually compiling data from five different sources, formatting it in Excel, and then drafting emails based on that data. It was tedious, repetitive, and prone to human error. Last year, I decided to stop doing that manually and build an automated AI workflow instead. It wasn’t about replacing my job; it was about removing the drudgery so I could focus on strategy.

Here is exactly how I set it up, the tools I used, and the one trade-off I had to accept.

### The Core Problem: Context Switching

The biggest drain on my productivity wasn’t the work itself; it was the context switching. I’d be writing a report, then switch to checking emails, then switch to updating a CRM. Each switch cost me about 15 minutes of reorientation time. I needed a system that could handle the "bridge" tasks—gathering data, summarizing it, and preparing the first draft—so I could just review and hit send.

### The Tools I Chose

I didn’t want a complex, expensive enterprise suite. I needed something that worked with tools I already used.

1.  **Zapier (or Make):** For the automation backbone. I chose Zapier because its interface is intuitive and it connects to almost everything. If you prefer more visual control over complex logic, Make is a great alternative, but Zapier was faster for me to set up.
2.  **Notion:** As my central knowledge base. I stored all my templates, client data, and standard operating procedures here.
3.  **ChatGPT (or any LLM API):** For the actual AI processing. I use the API version for more consistent output formatting, but the web interface works fine for simpler tasks.
4.  **Gmail:** For sending the final output.

### Step-by-Step Setup

#### 1. Define the Trigger
I started with a simple trigger: when a new row is added to a specific Google Sheets tab (let’s call it "Lead Data"), the workflow kicks off. This sheet is populated by a web form where potential clients submit their info.

#### 2. Enrich the Data
The first action in my Zapier workflow is to send the new row’s data (name, company, email, and a brief description of their needs) to an AI model. I use a prompt like this:

> "Analyze the following lead data. Identify the key pain points mentioned. Suggest three relevant blog posts or resources from our Notion library that could help them. Format the output as a JSON object with keys: 'pain_points', 'suggested_resources', and 'personalized_intro'."

This step takes about 5 seconds. The AI reads the lead’s description and matches it against my Notion content library (which I’ve indexed for search).

#### 3. Generate a Personalized Draft
The AI’s output is then passed to a second action: generating a personalized email draft. I use a prompt that includes my brand voice guidelines:

> "Using the 'personalized_intro' from the previous step, write a short, friendly email to [Lead Name]. Mention their company name and one specific pain point. Keep it under 150 words. Do not use buzzwords like 'synergy' or 'leverage'."

#### 4. Format and Send
The final step is to take that email draft, format it nicely in HTML, and send it via Gmail. I also log the sent email back into Notion for tracking.

### The One Honest Limitation

The biggest trade-off is **nuance**. AI is great at structure and tone, but it doesn’t truly *know* your client. In my first month, I sent an email that sounded slightly off because the AI misinterpreted a technical term. I had to add a manual review step: the email goes to my "Drafts" folder first, not directly to the recipient. I spend about 30 seconds reading it before hitting send. This small delay ensures quality without killing efficiency.

### Why This Works

This workflow doesn’t just save time; it ensures consistency. Every lead gets a personalized, relevant response within minutes, not hours. It also frees me up to focus on high-value tasks like closing deals or creating new content, rather than chasing down data.

If you’re just starting out, don’t try to automate everything at once. Start with one small, repetitive task. Build the workflow, test it, and then expand. The goal isn’t to eliminate work; it’s to eliminate the work that doesn’t require your unique human insight.
