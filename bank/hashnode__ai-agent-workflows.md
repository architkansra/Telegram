# AI agent workflows

# Building AI Agent Workflows That Actually Ship

I spent six months building agent systems that failed in production before I understood the pattern. The tutorials make it look simple: chain some LLM calls, add a few tools, watch it reason. Reality hits different.

Here's what works, what doesn't, and the specific architecture I use now.

## The Core Insight

Agents aren't chatbots with tools. They're **state machines with memory**.

Every production agent I've seen fail did so because it treated reasoning as a single linear pass. Real workflows need: explicit state, checkpointing, and the ability to roll back when a tool call hallucinates a file path or an API returns a 500.

## Architecture That Survives Contact

### 1. Define States Explicitly

```python
# states.py
from enum import Enum

class AgentState(Enum):
    PLANNING = "planning"
    EXECUTING = "executing"
    VALIDATING = "validating"
    ROLLING_BACK = "rolling_back"
    COMPLETE = "complete"
    FAILED = "failed"
```

Don't use strings. Don't infer state from context. The state machine is your debugging lifeline.

### 2. Checkpoint Every Transition

```python
# checkpoint.py
import json
import sqlite3
from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Any

@dataclass
class Checkpoint:
    workflow_id: str
    step: int
    state: str
    context: dict
    timestamp: str

class CheckpointStore:
    def __init__(self, db_path: str = "checkpoints.db"):
        self.conn = sqlite3.connect(db_path)
        self._init_schema()
    
    def _init_schema(self):
        self.conn.execute("""
            CREATE TABLE IF NOT EXISTS checkpoints (
                workflow_id TEXT,
                step INTEGER,
                state TEXT,
                context TEXT,
                timestamp TEXT,
                PRIMARY KEY (workflow_id, step)
            )
        """)
    
    def save(self, cp: Checkpoint):
        self.conn.execute(
            "INSERT OR REPLACE INTO checkpoints VALUES (?, ?, ?, ?, ?)",
            (cp.workflow_id, cp.step, cp.state, 
             json.dumps(cp.context), cp.timestamp)
        )
        self.conn.commit()
    
    def load_latest(self, workflow_id: str) -> Checkpoint | None:
        row = self.conn.execute(
            "SELECT * FROM checkpoints WHERE workflow_id = ? ORDER BY step DESC LIMIT 1",
            (workflow_id,)
        ).fetchone()
        if row:
            return Checkpoint(
                workflow_id=row[0], step=row[1], state=row[2],
                context=json.loads(row[3]), timestamp=row[4]
            )
        return None
```

This saved me three times last quarter when a downstream API changed its response format. Rolled back to the last valid checkpoint, patched the parser, resumed.

### 3. Tools Return Structured Results, Not Strings

```python
# tools.py
from dataclasses import dataclass
from typing import Generic, TypeVar

T = TypeVar('T')

@dataclass
class ToolResult(Generic[T]):
    success: bool
    data: T | None
    error: str | None
    metadata: dict

def read_file(path: str) -> ToolResult[str]:
    try:
        with open(path, 'r') as f:
            content = f.read()
        return ToolResult(True, content, None, {"size": len(content)})
    except FileNotFoundError:
        return ToolResult(False, None, f"File not found: {path}", {})
    except PermissionError:
        return ToolResult(False, None, f"Permission denied: {path}", {})
    except Exception as e:
        return ToolResult(False, None, str(e), {})
```

The agent's reasoning loop checks `result.success` before proceeding. No more parsing "Error: ..." from a string blob.

### 4. The Reasoning Loop

```python
# agent.py
from typing import Callable
from states import AgentState
from checkpoint import CheckpointStore, Checkpoint
from tools import ToolResult

class Agent:
    def __init__(
        self,
        llm_client,
        tools: dict[str, Callable],
        checkpoint_store: CheckpointStore,
        max_steps: int = 20
    ):
        self.llm = llm_client
        self.tools = tools
        self.checkpoints = checkpoint_store
        self.max_steps = max_steps
    
    def run(self, workflow_id: str, goal: str, initial_context: dict = None):
        context = initial_context or {}
        context["goal"] = goal
        
        # Resume from checkpoint if exists
        cp = self.checkpoints.load_latest(workflow_id)
        if cp:
            context = cp.context
            step = cp.step + 1
            state = AgentState(cp.state)
        else:
            step = 0
            state = AgentState.PLANNING
        
        while step < self.max_steps and state not in (AgentState.COMPLETE, AgentState.FAILED):
            # Save checkpoint BEFORE each step
            self.checkpoints.save(Checkpoint(
                workflow_id=workflow_id,
                step=step,
                state=state.value,
                context=context,
                timestamp=datetime.utcnow().isoformat()
            ))
            
            if state == AgentState.PLANNING:
                state, context = self._plan(workflow_id, context)
            elif state == AgentState.EXECUTING:
                state, context = self._execute(workflow_id, context)
            elif state == AgentState.VALIDATING:
                state, context = self._validate(workflow_id, context)
            elif state == AgentState.ROLLING_BACK:
                state, context = self._rollback(workflow_id, context)
            
            step += 1
        
        return context
    
    def _plan(self, workflow_id: str, context: dict) -> tuple[AgentState, dict]:
        prompt = f"""Goal: {context['goal']}
Available tools: {list(self.tools.keys())}
Previous steps: {context.get('history', [])}

Return JSON: {{"plan": ["step1", "step2", ...], "reasoning": "..."}}"""
        
        response = self.llm.complete(prompt, response_format="json")
        plan = response["plan"]
        context["plan"] = plan
        context["current_step_index"] = 0
        context.setdefault("history", []).append({"phase": "planning", "plan": plan})
        
        return AgentState.EXECUTING, context
    
    def _execute(self, workflow_id: str, context: dict) -> tuple[AgentState, dict]:
        plan = context["plan"]
        idx = context["current_step_index"]
        
        if idx >= len(plan):
            return AgentState.VALIDATING,
