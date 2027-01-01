# AI agent workflows

# Building Deterministic AI Agent Workflows

I spent three months debugging a single agent loop before I realized the problem wasn't the model—it was the workflow. The agent kept hallucinating citations, getting stuck in infinite retry loops, and outputting JSON that broke my parser. Once I stopped treating the LLM as a magic black box and started designing the workflow like a state machine, the failure rate dropped from roughly 40 percent to under 5 percent.

Here is how I structure AI agent workflows, the exact tools I use, and the one trade-off I still live with.

## What I mean by an agent workflow

To me, an agent workflow is a directed graph of LLM calls. Each node does one specific job—extract, transform, validate, or route—and passes structured state to the next node. It is not a single prompt that hopes for the best. It is a pipeline where the model is a component, not the entire architecture.

I keep the graph explicit. If a step can fail, I code the failure path. If a step needs human review, I insert a pause. This makes the system debuggable instead of mysterious.

## The stack I use

- **Language:** Python 3.11
- **Orchestration:** LangGraph for stateful, cyclic graph execution
- **LLM provider:** OpenAI API
- **Models:** `gpt-4o-mini` for routing and classification, `gpt-4o` for synthesis and writing
- **Validation:** Pydantic v2 for strict input/output schemas
- **State storage:** Redis for checkpoints and conversation history
- **Retry policy:** 3 attempts with exponential backoff, capped at 30 seconds per call

## A concrete workflow: research-to-brief pipeline

I built this to turn raw source documents into formatted briefs. It has five nodes.

### 1. Router

Input: raw text or URL content.  
Model: `gpt-4o-mini`, temperature 0.  
Output: a JSON object with `category`, `priority`, and `requires_web_search` (boolean).

The router decides which downstream branch to activate. If `requires_web_search` is true, the workflow pauses for a tool-calling node; otherwise it skips directly to drafting. This prevents unnecessary tool calls and saves tokens.

### 2. Extractor

Input: source text.  
Model: `gpt-4o`, temperature 0.2.  
Output: Pydantic-validated list of entities, claims, and dates with confidence scores between 0 and 1.

I constrain the output schema so strictly that any extra field causes a validation error and triggers a retry. The model cannot ramble. It must return exactly what the schema defines.

### 3. Drafter

Input: extracted entities and user brief requirements.  
Model: `gpt-4o`, temperature 0.7.  
Output: markdown draft under 800 words.

The drafter receives only the validated facts, not the raw source. This reduces hallucination because the model is working from structured data rather than trying to read and summarize in one pass.

### 4. Critic

Input: draft and original source facts.  
Model: `gpt-4o`, temperature 0.  
Output: pass/fail verdict plus a list of specific corrections.

The critic checks every claim in the draft against the extracted entity list. If a claim appears in the draft but not in the extractor output, it is flagged. The critic runs a maximum of two correction loops. If it fails twice, the workflow escalates to a human review queue instead of spinning forever.

### 5. Assembler

Input: approved draft and metadata.  
Output: final markdown file with frontmatter.
