# AI workflows

# How I Built an AI Workflow That Runs While I Sleep

I spend my mornings debugging a pipeline that turns raw client notes into formatted proposals. The system I built does not write my work for me. It handles the predictable middle: transcription, extraction, formatting, and delivery. What remains is my judgment at the start and my approval at the end.

Here is the actual stack I use, with the numbers attached.

**Step 1: Capture.** I record client calls on my phone and drop the audio into a private Dropbox folder. A Make.com scenario watches that folder. When a new file lands, it sends the audio to Whisper through the OpenAI API. Transcription takes about ninety seconds for a thirty-minute call.

**Step 2: Extraction.** The transcript lands in a Google Sheet. An Apps Script sends each row to a large language model with a prompt I wrote once and refined over six months. The prompt asks for client name, project type, deliverables discussed, deadlines mentioned, and next steps. The model returns JSON. I parse that into separate columns.

**Step 3: Drafting.** Another Make.com scenario pulls the completed row and writes a proposal draft in Notion using a template I keep in my workspace. It inserts the extracted fields, applies my standard pricing table, and tags the document for review.

**Step 4: Delivery.** When I mark a Notion page as "approved," the workflow generates a PDF, attaches it to an email draft in Gmail, and sends me a Slack notification. I hit send. The whole chain, from audio file to email draft, runs in under four minutes.

I charge a flat project fee that used to take me three hours of admin work per client. Now that same block of work takes me twenty minutes, mostly spent reading the draft and changing two sentences. Across ten clients a month, that is roughly twenty-five hours reclaimed.

The honest limitation is context decay. If a client references something from a call three months ago, the model has no memory of it unless I manually paste that history into the prompt. The workflow is fast, but it is stateless. I still have to be the long-term memory.

If you are building something similar, start with one narrow task. Do not try to automate your entire business at once. Pick the repetitive step you hate most, connect two tools, and run it for thirty days before adding the third.
