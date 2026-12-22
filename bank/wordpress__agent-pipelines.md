# Agent pipelines

# Building Agent Pipelines That Actually Ship

I spent six months last year debugging a pipeline that worked perfectly in my notebook but fell apart the moment real traffic hit it. The problem wasn't the models—it was the plumbing between them.

## What an Agent Pipeline Actually Is

An agent pipeline chains multiple LLM calls together where each step's output feeds the next step's input. Simple in theory. In practice, you're managing context windows, retry logic, structured output validation, and cost tracking across five to fifteen sequential calls.

My current production pipeline runs eight stages: classification → entity extraction → fact retrieval → reasoning → drafting → critique → revision → formatting. Each stage has its own prompt, model, and failure mode.

## The Architecture That Held Up

**Stage isolation** saved me. Every stage runs as an independent function with a strict contract: input schema, output schema, max tokens, temperature, timeout. No shared state. No global variables. If stage three fails, I retry stage three—not the whole chain.

```python
class PipelineStage:
    def __init__(self, name, prompt_template, model, output_schema, max_retries=2):
        self.name = name
        self.prompt_template = prompt_template
        self.model = model
        self.output_schema = output_schema
        self.max_retries = max_retries
    
    def run(self, input_data):
        for attempt in range(self.max_retries):
            try:
                response = self.model.complete(
                    prompt=self.prompt_template.format(**input_data),
                    response_format=self.output_schema,
                    temperature=0.1
                )
                return self.output_schema.parse(response)
            except ValidationError as e:
                if attempt == self.max_retries - 1:
                    raise PipelineError(f"{self.name} failed validation: {e}")
                continue
```

**Structured outputs** are non-negotiable. I use Pydantic models for every stage's return type. The critique stage returns a `CritiqueResult` with fields: `issues: List[Issue]`, `severity: Literal["blocker", "major", "minor"]`, `suggested_fixes: List[str]`. The revision stage consumes exactly that schema. No parsing regex. No hoping the model formats JSON correctly.

**Context management** matters more than prompt engineering. I cap each stage at 4,000 input tokens. The retrieval stage returns only the top three chunks ranked by cosine similarity, not the full document. The drafting stage receives the outline plus retrieved chunks—nothing else. I learned this after a 128k context window cost me $47 on a single run that produced garbage because the model attended to irrelevant history.

## Tools I Actually Use

- **Instructor** for structured output validation—catches schema violations before they propagate
- **LangSmith** for tracing—shows me exactly which stage added latency or hallucinated
- **Redis** for caching stage outputs—idempotency keys let me retry failed stages without re-running predecessors
- **Prometheus** metrics on each stage: latency p50/p99, token count, cost, error rate by type

## The Honest Trade-off

**Debugging gets exponentially harder.** When a single prompt produces bad output, you fix the prompt. When stage six produces bad output because stage three extracted the wrong entity and stage four retrieved irrelevant chunks and stage five reasoned from garbage—you're reading traces for an hour. I added a "replay from stage N" CLI command that re-runs the pipeline from any stage with captured inputs. Still painful.

## Cost Reality

Eight stages averaging 1,200 input + 800 output tokens each on GPT-4o-mini: roughly $0.018 per pipeline run. On GPT-4o: $0.32. I route simple classifications to Haiku, complex reasoning to 4o, formatting to 4o-mini. A router stage at the front saves 60% on volume.

## What I'd Build Next

A visual pipeline builder that exports the same YAML config my code reads. Right now, changing the pipeline means editing Python, redeploying, and praying. Non-engineers on my team can't iterate. That's the bottleneck—not model quality, not prompt design, but the deployment friction between idea and running pipeline.
