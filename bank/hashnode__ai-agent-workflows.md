# AI agent workflows

# AI Agent Workflows

I design AI agents to handle repetitive tasks without human intervention. My workflow follows a clear four‑step structure.

## 1. Define the objective and break it into sub‑tasks
I start by writing a single sentence that captures the end goal, then split it into discrete sub‑tasks.  
For a content‑generation agent, the sub‑tasks are research, outline creation, drafting, and editing.

## 2. Write modular prompts
Each sub‑task gets its own prompt template stored in a YAML file.  
- Research: 300 tokens, cost ≈ $0.006  
- Outline: 200 tokens, cost ≈ $0.004  
- Drafting: 500 tokens, cost ≈ $0.010  
- Editing: 150 tokens, cost ≈ $0.003  

I keep the total token budget under 1,200 tokens to stay within a modest budget.

## 3. Chain the agents with a controller
I use LangChain’s `SequentialChain` to run the prompts in order.  
- The controller waits an average of 0.6 seconds for the OpenAI GPT‑4 response.  
- Each API call costs about $0.015 per 1,000 tokens.  

The chain looks like this in code:

```python
from langchain.chains import SequentialChain
from langchain.prompts import PromptTemplate
from langchain.llms import OpenAI

research_prompt = PromptTemplate.from_yaml("research.yaml")
outline_prompt = PromptTemplate.from_yaml("outline.yaml")
draft_prompt = PromptTemplate.from_yaml("draft.yaml")
edit_prompt = PromptTemplate.from_yaml("edit.yaml")

chain = SequentialChain(
    [
        research_prompt,
        outline_prompt,
        draft_prompt,
        edit_prompt,
    ],
    llm=OpenAI(temperature=0.2),
    verbose=False,
)
```

## 4. Add memory and validation
I store the last ten exchanges in a Pinecone vector index so the agent can recall earlier decisions.  
After drafting, a validation agent checks:
- Word count ≤ 800  
- Plagiarism score < 5 %  

If validation fails, the flow loops back to the drafting step.

## Honest limitation
The biggest trade‑off is latency. Adding extra validation steps can increase total runtime by up to 30 %, which may affect real‑time use cases. This latency is the price I pay for higher accuracy and reduced manual review.
