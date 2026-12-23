# AI agent workflows

# Building Reliable AI Agent Workflows That Actually Work in Production

I've spent the last two years building agent-based systems that handle everything from code review automation to customer support triage. Most tutorials show you how to wire up a LangChain chain in fifteen minutes. They don't show you what happens when your agent loops for forty-five minutes burning through $12 in API costs because it got stuck on a malformed JSON response from a third-party API.

Here's what I've learned building workflows that run unattended for weeks at a time.

## The Architecture That Survives Contact with Reality

Every production agent workflow I've shipped follows the same skeleton:

```
Input Validation → Planning → Execution with Checkpoints → Verification → Output Formatting
```

The checkpoints are the part everyone skips. Without them, a single transient failure means restarting from scratch.

### Input Validation: The Gate You Can't Skip

My validation layer rejects about 23% of incoming requests before they ever touch an LLM. Here's the actual schema I use for a code review agent:

```python
from pydantic import BaseModel, Field, validator
from typing import Literal, Optional
import re

class CodeReviewRequest(BaseModel):
    repository_url: str = Field(..., pattern=r"^https://github\.com/[\w-]+/[\w-]+$")
    pr_number: int = Field(..., gt=0, le=100000)
    focus_areas: list[Literal["security", "performance", "style", "architecture", "tests"]] = Field(
        default_factory=lambda: ["security", "performance", "architecture"]
    )
    max_files: int = Field(default=20, ge=1, le=50)
    severity_threshold: Literal["low", "medium", "high", "critical"] = "medium"
    
    @validator("repository_url")
    def validate_repo_accessible(cls, v):
        # Quick HEAD request to verify repo exists and is public
        # or we have token access. Fail fast.
        return v
```

This catches malformed URLs, private repos we can't access, PR numbers that don't exist, and scope creep (someone asking to review 200 files). The validator makes one cheap HTTP HEAD request. Cost: ~50ms. Savings: thousands of tokens on doomed runs.

### Planning: Explicit Over Implicit

Early on, I let agents plan dynamically. "Here's the task, figure out the steps." Disaster. The agent would hallucinate tools, assume APIs that didn't exist, or create circular dependencies.

Now every workflow has a static plan template with parameterized steps:

```yaml
# code_review_plan.yaml
steps:
  - id: fetch_pr_context
    tool: github.get_pr_files
    params:
      repo: "{repository_url}"
      pr: "{pr_number}"
      max_files: "{max_files}"
    checkpoint: true
    timeout_seconds: 30
    retry: 2
  
  - id: analyze_security
    tool: llm.analyze
    params:
      prompt_template: "security_review.j2"
      context: "{{ fetch_pr_context.output }}"
      focus: "security"
    checkpoint: true
    depends_on: [fetch_pr_context]
    timeout_seconds: 120
    retry: 1
  
  - id: analyze_performance
    tool: llm.analyze
    params:
      prompt_template: "performance_review.j2"
      context: "{{ fetch_pr_context.output }}"
      focus: "performance"
    checkpoint: true
    depends_on: [fetch_pr_context]
    timeout_seconds: 120
    retry: 1
  
  - id: synthesize_findings
    tool: llm.synthesize
    params:
      prompt_template: "synthesis.j2"
      security_findings: "{{ analyze_security.output }}"
      performance_findings: "{{ analyze_performance.output }}"
      threshold: "{severity_threshold}"
    checkpoint: true
    depends_on: [analyze_security, analyze_performance]
    timeout_seconds: 60
    retry: 0  # Synthesis failing means something upstream is wrong
  
  - id: format_output
    tool: formatter.markdown
    params:
      template: "report_template.md"
      findings: "{{ synthesize_findings.output }}"
    checkpoint: true
    depends_on: [synthesize_findings]
    timeout_seconds: 10
```

The YAML lives in version control. Changes go through code review. I can diff plans. I can roll back. The agent executor is a generic 200-line Python class that reads this spec and runs it. Adding a new workflow means writing a new YAML file and prompt templates—not new Python code.

### Execution with Checkpoints: The Insurance Policy

Each step writes its output to a checkpoint store (Redis with 7-day TTL, or PostgreSQL for audit-heavy workflows). The key structure:

```
checkpoint:{workflow_id}:{step_id} → {
  "status": "completed|failed|running",
  "output": {...},
  "started_at": "ISO8601",
  "completed_at": "ISO8601",
  "attempt": 1,
  "tokens_used": 4521,
  "cost_usd": 0.0134
}
```

When a step fails, the executor checks `retry` count. If retries exhausted, it marks the workflow failed and alerts. If retries remain, it backs off exponentially (2s, 4s, 8s) and re-runs just that step. Downstream steps that depend on it stay in "pending" state.

This means a transient GitHub API 500 on step 1 doesn't force re-running the expensive LLM analysis steps. I've seen this save 60-80% of retry costs.

### Verification: Trust But Verify Every Output

LLMs hallucinate. Tools return malformed data. Upstream APIs change schemas. Every step output passes through a validator before the next step runs.

For the security analysis step, the validator checks:

```python
class SecurityFinding(BaseModel):
    file_path: str
    line_start: int = Field(ge=1)
    line_end: int = Field(ge=1)
    severity: Literal["low", "medium", "high", "critical"]
    cwe_id: Optional[str] = Field(None, pattern=r"^CWE-\d+$")
    description: str = Field(min_length=20, max_length=500)
    suggested_fix: Optional[str] = Field(None, max_length=1000)

class SecurityAnalysisOutput(BaseModel):
    findings: list[SecurityFinding] = Field(max_items=100)
    files_analyzed: int = Field(ge=0)
    tokens_used: int = Field(ge=0)
    
    @validator("findings")
    def no_duplicate_findings(cls, v):
        seen = set()
        for f in v:
            key = (f.file_path, f.line_start, f
