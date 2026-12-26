# AI workflows

# Building AI Workflows That Actually Save You Time

Most people treat AI like a magic wand: you ask a question, you get an answer, you move on. But if you want to actually change how you work, you need to treat AI like a junior assistant who needs very specific instructions. I stopped trying to get "perfect" answers from a single prompt and started building workflows instead. Here is how I set up my own system, the tools I use, and the one thing that still trips me up.

### The Core Idea: Chain, Don’t Just Chat

A workflow is simply a sequence of tasks where the output of one step becomes the input for the next. I don’t ask an AI to "write my blog post." I ask it to "extract key points from this PDF," then I take those points and ask it to "draft an outline," then I take that outline and ask it to "write the first draft."

This works because each step is small and manageable. It reduces hallucinations and gives you more control over the final output.

### The Tools I Use

I keep it simple. You don’t need expensive enterprise software.

1.  **Notion**: I use this as my central hub. I create a template for each project. The template has sections for "Raw Data," "Outline," "Draft," and "Final."
2.  **Make.com (formerly Integromat)**: This is the glue. I use Make to connect Notion to AI tools. When I add a new row in Notion, Make triggers an AI task.
3.  **OpenAI API or Claude API**: I use these directly through Make. I don’t use the chat interface for workflows. I use the API because it’s faster, cheaper, and can be automated.
4.  **Google Sheets**: For data-heavy tasks, I pull data from Sheets, let the AI analyze it, and push the results back.

### A Concrete Example: Blog Post Workflow

Here is exactly how I build a blog post workflow:

1.  **Input**: I paste a URL or upload a PDF into Notion.
2.  **Step 1 - Extraction**: Make.com sends the text to an AI model with the prompt: "Extract the 5 main arguments from this text. Return them as a bulleted list."
3.  **Step 2 - Outline**: The output from Step 1 is sent to another AI model with the prompt: "Create a detailed blog post outline based on these arguments. Include a hook, 3 subheadings, and a conclusion."
4.  **Step 3 - Drafting**: The outline is sent to a third AI model with the prompt: "Write a 1000-word blog post using this outline. Use a conversational tone."
5.  **Step 4 - Review**: The draft is saved back to Notion. I read it, make edits, and hit publish.

This takes me about 10 minutes of setup time, and then the AI does the heavy lifting. I still edit, but I’m editing structure, not starting from a blank page.

### The One Limitation: Context Window Fatigue

The biggest problem I face is context window limits. If I feed a 50-page document into an AI, it might forget the beginning by the time it reaches the end. To fix this, I break large documents into smaller chunks before feeding them to the AI. I also use "summary" steps. For example, I ask the AI to summarize each chapter, then use those summaries to build the final outline. This keeps the context manageable and the output accurate.

### Why This Works

Workflows turn AI from a novelty into a utility. You stop thinking about "what should I ask?" and start thinking about "what process can I automate?" Once you set up the workflow, it runs every time. You just provide the input, and the output is consistent.

Start small. Pick one repetitive task you do every week. Build a simple two-step workflow for it. Test it. Refine it. Then scale up.
