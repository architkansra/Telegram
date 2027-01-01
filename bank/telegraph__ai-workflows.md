# AI workflows

# Building AI Workflows That Actually Save Time (And How I Avoid the Trap)

I used to think "AI workflow" meant buying a fancy dashboard and watching a robot do everything. It didn’t. My first attempt was a disaster: I connected my CRM to an LLM, told it to "write emails," and spent three hours fixing hallucinated client names and awkward tone shifts. The automation was faster, but the output was unusable without heavy editing. That was the lesson: AI doesn’t replace the workflow; it replaces the *drudgery* within it.

Here is the concrete, no-nonsense way I structure AI workflows now. It’s not magic. It’s just careful engineering of prompts and human checkpoints.

### 1. The "Human-in-the-Loop" Architecture

The biggest mistake people make is trying to go fully autonomous too soon. I start with a **Human-in-the-Loop (HITL)** model.

*   **Step 1: Input Collection.** I gather raw data (emails, meeting notes, raw text) into a single folder or database. No AI touches it yet.
*   **Step 2: AI Drafting.** I use a tool like **Notion AI** or **Microsoft Copilot** to draft the first version. I don’t ask it to "write the report." I ask it to "summarize these 10 bullet points into a 3-paragraph executive summary, keeping a professional but urgent tone."
*   **Step 3: Human Review.** I read the output. I fix the tone. I verify facts. This is where the value is added.
*   **Step 4: Output Distribution.** Only after I approve the content does it go to the final destination (email, Slack, CMS).

**Why this works:** You get 80% of the speed with 100% of the accuracy. The AI handles the structure; you handle the nuance.

### 2. The Tools I Actually Use

I don’t need 15 different apps. I use three core tools:

1.  **Notion:** For organizing the raw input and storing the final output. It’s my single source of truth.
2.  **Zapier or Make.com:** For connecting apps. If a new lead comes into my CRM, Zapier triggers a workflow.
3.  **ChatGPT (or similar LLM):** For the actual heavy lifting—drafting, summarizing, or coding.

**Concrete Example:**
I have a Zapier automation that watches my Gmail for emails with the subject line "Invoice." When one arrives, Zapier extracts the attachment, sends the text to an LLM via an API call, and asks it to "extract the vendor name, amount, and due date." The LLM returns a JSON object. Zapier then creates a row in my Notion database with that data. I don’t have to manually type anything.

### 3. The One Honest Limitation: Context Window Fatigue

The biggest trade-off in AI workflows is **context window fatigue**. LLMs have a limit on how much information they can "remember" in a single conversation. If you feed a 50-page document into an AI and ask it to find specific errors, it might miss details because it’s trying to process everything at once.

**My Fix:** I break large tasks into smaller chunks. Instead of asking an AI to "edit this 10,000-word manuscript," I ask it to "edit this 1,000-word chapter for clarity." I do this 10 times. It’s slower, but the quality is higher. I also use tools like **LongShot** or **Jasper** that are designed to handle larger contexts, but even they have limits.

### 4. How to Start Today (No Code Required)

You don’t need to be a developer. Here’s how I set up my first workflow in under an hour:

1.  **Pick one repetitive task.** For me, it was writing weekly newsletter summaries.
2.  **Create a template.** In Notion, I created a template with placeholders for [Topic], [Key Points], and [Call to Action].
3.  **Write a prompt.** I saved a prompt in my notes: "Act as a newsletter editor. Take these bullet points and turn them into a 200-word engaging summary. Use a conversational tone."
4.  **Test it.** I pasted my bullet points into the prompt and hit generate.
5.  **Refine.** I edited the output. If it was good, I saved the prompt. If not, I tweaked the prompt.

### 5. The Mistake I Made (And You Should Avoid)

I once tried to automate my entire content calendar. I connected my social media scheduler to an AI that would "generate a week’s worth of posts." The result was generic, soulless, and missed the mark entirely. I lost more time editing than I saved by automating.

**The Lesson:** Automate the *process*, not the *creativity*. Let AI handle the structure, the data entry, and the first draft. Let *you* handle the voice, the strategy, and the final polish.

### Final Thought

AI workflows aren’t about replacing humans. They’re about removing the friction between you and your best work. Start small. Automate one thing. Get it right. Then scale. Don’t try to build a robot army on day one. Build a better assistant.
