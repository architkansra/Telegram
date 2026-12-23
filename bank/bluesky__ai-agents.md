# AI agents

# Building a Research Agent That Doesn't Lie

I've been running a document-analysis agent against my consulting notes for months. Stack: GPT-4o through the OpenAI API, LangGraph for orchestration, Chroma as a local vector store. Pipeline is plain: ingest PDF, chunk at 800 tokens with 100 overlap, embed with text-embedding-3-small, retrieve top-5, generate summary with citation spans. End-to-end runs about 9 seconds per 20-page doc at roughly $0.03.

The part that actually saves me time isn't the summary—it's the forced quote spans with page numbers. I click through and verify in about 30 seconds instead of re-reading whole documents.

The catch: when the source is ambiguous, the model still writes a confident paragraph. I mitigated it by adding a "no evidence found" fallback and requiring every claim to carry a quote span. That cut the confident-but-wrong outputs sharply, but didn't eliminate them.

My rule now: the agent drafts, I verify every cited passage, and anything without a clean quote goes straight to the trash. If you're building one, start with the fallback logic, not the model choice.
