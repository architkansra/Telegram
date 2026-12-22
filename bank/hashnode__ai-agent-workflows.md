# AI agent workflows

# Building Reliable AI Agent Workflows: What Actually Works in Production

I've spent the last two years putting agent-based systems into production across three different companies. Most tutorials show you a clean LangChain diagram with three boxes and arrows. Reality looks different. Here's what I've learned the hard way.

## The Architecture That Survives Contact with Reality

**Single-agent loops fail.** They get stuck, hallucinate tool calls, or spiral into infinite retries. The pattern that works: a lightweight orchestrator coordinating specialized sub-agents, each with a single responsibility and a hard timeout.

```
┌─────────────────────────────────────┐
│         Orchestrator (LLM)          │
│  - Receives user intent             │
│  - Delegates to sub-agents          │
│  - Aggregates results               │
│  - Handles fallbacks                │
└──────────────┬──────────────────────┘
               │
    ┌──────────┼──────────┐
    ▼          ▼          ▼
┌───────┐ ┌─────────┐ ┌────────┐
│Search │ │ Analysis│ │ Writer │
│Agent  │ │ Agent   │ │ Agent  │
└───┬───┘ └────┬────┘ └────┬───┘
    │          │          │
    └──────────┴──────────┘
         Shared Context Store
```

## Concrete Implementation Details

### 1. Context Management That Doesn't Explode

Each sub-agent writes to a structured context object—not a conversation history. I use a Pydantic model that gets passed by reference:

```python
class AgentContext(BaseModel):
    user_query: str
    search_results: List[SearchResult] = []
    extracted_facts: List[Fact] = []
    draft_sections: Dict[str, str] = {}
    citations: Dict[str, List[str]] = {}
    errors: List[str] = []
    iteration: int = 0
```

The orchestrator increments `iteration` on each loop. Hard stop at 5 iterations. This prevents the "agent keeps researching forever" problem.

### 2. Tool Calling With Retry Budgets

Every tool gets a retry budget, not infinite retries. My wrapper:

```python
class ToolWithBudget:
    def __init__(self, tool, max_retries=2, timeout=30):
        self.tool = tool
        self.max_retries = max_retries
        self.timeout = timeout
    
    async def __call__(self, **kwargs):
        for attempt in range(self.max_retries + 1):
            try:
                return await asyncio.wait_for(
                    self.tool(**kwargs), 
                    timeout=self.timeout
                )
            except Exception as e:
                if attempt == self.max_retries:
                    raise ToolExhaustedError(
                        f"{self.tool.__name__} failed after {self.max_retries} retries"
                    ) from e
                await asyncio.sleep(2 ** attempt)  # exponential backoff
```

Search agent gets 2 retries, 30-second timeout. Analysis agent gets 1 retry, 45-second timeout. Writer gets 0 retries—if it fails, the orchestrator falls back to a template.

### 3. Structured Outputs, Not Prompt Engineering

Stop asking the LLM to "return JSON." Use function calling / tool use with strict schemas. Example for the search agent:

```python
class SearchPlan(BaseModel):
    queries: List[str] = Field(
        min_items=2, max_items=5,
        description="Distinct search queries covering different angles"
    )
    reasoning: str = Field(description="Why these queries")

search_tool = {
    "name": "plan_searches",
    "description": "Plan search queries for the research topic",
    "parameters": SearchPlan.model_json_schema()
}
```

The model *must* conform. No parsing failures. No "here's my thinking:" preamble in the output.

## The Orchestrator Prompt (Actual Text I Use)

```
You are an orchestrator coordinating specialized agents. You have access to:
- plan_searches: Create 2-5 search queries
- execute_search: Run queries and return top 10 results each
- extract_facts: Pull verifiable claims with citations from results
- write_section: Draft one section using extracted facts
- finalize: Assemble sections into final output

Rules:
1. Never call the same tool twice in a row
2. Maximum 5 total tool calls
3. If extract_facts returns < 3 facts, you MUST call plan_searches again with new angles
4. If any tool fails, note the error and continue with available data
5. Call finalize only when you have ≥ 3 sections with ≥ 2 citations each

Context: {{context_json}}
```

The "never call the same tool twice" rule prevents loops. The minimum-facts threshold forces breadth. The error-handling rule means partial results still produce output.

## Observability That Catches Silent Failures

I log every tool call with: agent name, tool name, input hash, latency_ms, success/error, output token count. A daily query catches regressions:

```sql
SELECT 
  agent_name,
  tool_name,
  COUNT(*) as calls,
  AVG(latency_ms) as avg_latency,
  SUM(CASE WHEN success THEN 0 ELSE 1 END) as failures,
  AVG(output_tokens) as avg_output_tokens
FROM agent_logs
WHERE timestamp > NOW() - INTERVAL '24 hours'
GROUP BY agent_name, tool_name
HAVING failures > 0 OR avg_latency > 10000
```

This caught a case where the search API started returning 500s but the agent kept retrying with the same query—burning budget without progress.

## Cost Control in Practice

| Agent | Model | Avg Tokens/Run | Cost/Run (USD) |
|-------|-------|----------------|----------------|
| Orchestrator | GPT-4o | ~2,800 | $0.014 |
| Search Planner | GPT-4o-mini | ~600 | $0.0003 |
| Fact Extractor | GPT-4o-mini | ~1,200 | $0.0006 |
| Section Writer | GPT-4o | ~3,500 | $0.0175 |
| **Total** | | **~8,100** | **~$0.032** |

At 1,000 runs/day: ~$960/month. The orchestrator and writer use the expensive model; planners and extractors run on mini. This split matters.

## One Honest Limitation

**The system degrades gracefully but silently.** If the search API returns garbage results, the fact extractor still extracts "facts" from them, the writer cites them confidently, and the output looks authoritative. I
