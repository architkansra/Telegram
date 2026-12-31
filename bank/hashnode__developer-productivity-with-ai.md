# Developer productivity with AI

# How I Systematically Use AI to Ship Code Faster (Without Review Fatigue)

I used to treat AI coding assistants like an interactive search engine: open a chat window, paste an error trace or an architecture question, copy the answer back, and spend twenty minutes fixing hallucinated imports. That workflow barely broke even on time.

Real leverage came when I stopped treating models like senior engineers and started treating them like hyper-fast, junior pair programmers who excel at high-volume, low-context grunt work. By integrating AI strictly into deterministic parts of my workflow, I cut development cycles on repetitive tasks by roughly 40% while keeping code quality intact.

Here is the exact framework I use to extract genuine productivity from AI without drowning in review debt.

---

## 1. Schema-Driven Scaffolding

Writing type definitions, ORM models, and data transfer objects (DTOs) by hand is necessary, tedious work. This is the single highest-return use case for an LLM because schemas follow strict mathematical transformations.

When I design a new service, I write the core database table in raw SQL first:

```sql
CREATE TABLE billing_subscriptions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id),
    status VARCHAR(32) NOT NULL,
    current_period_end TIMESTAMP WITH TIME ZONE NOT NULL,
    metadata JSONB DEFAULT '{}'::jsonb
);
```

Instead of manually typing the corresponding Go structs, TypeScript interfaces, and Pydantic validation models, I feed the SQL schema into the model with a strict prompt:

> *"Convert this PostgreSQL schema into a TypeScript strict interface and a Zod validation schema. Do not explain anything. Output only code."*

Because the source of truth is explicit, the model rarely invents fields. What previously took 15 minutes of manual keystrokes and double-checking types now takes 20 seconds.

---

## 2. Generating Adversarial Unit Tests

Most engineers write "happy path" tests first and reluctantly add edge cases later. I reverse this with AI. 

I write the core business logic function myself, ensuring the algorithm and domain rules are correct. Then, I prompt the model specifically for failure scenarios:

```python
def calculate_prorated_refund(amount_paid_cents: int, days_used: int, total_days: int) -> int:
    if total_days <= 0:
        raise ValueError("total_days must be positive")
    if days_used >= total_days:
        return 0
    remaining_days = total_days - days_used
    return (amount_paid_cents * remaining_days) // total_days
```

My prompt pattern:
> *"Look at this Python function. Generate 8 pytest test cases focusing exclusively on boundary conditions, integer division edge cases, negative inputs, and zero values. Do not test the happy path."*

The model will immediately return tests covering cases where `days_used` is negative, `amount_paid_cents` is zero, or inputs exceed expected bounds. It spots missing defensive guards faster than I can think through them manually.

---

## 3. Translating Esoteric Syntax

Nobody memorizes every tool's configuration format. Before using AI systematically, tasks like drafting complex Bash pipelines, `sed`/`awk` replacements, obscure `jq` transformations, or Nginx rewrite rules required fifteen minutes of reading Stack Overflow threads.

Now, I describe the transformation input and output directly:

* **Input:** A JSON payload with nested arrays.
* **Desired Output:** A flat CSV containing only three specific keys, sorted by timestamp.
* **Instruction:** "Give me the single `jq` command to achieve this."

The feedback loop here is immediate: I run the command on sample data locally. If it works, it goes into the script. If it fails, I throw it away. Because the blast radius is tiny and easily tested in isolation, this eliminates context-switching friction.

---

## 4. The One Trade-off: The Cognitive Review Tax

The biggest risk with AI-assisted engineering is **review fatigue**. 

When an assistant generates 80 lines of code in four seconds, your brain naturally treats it as "already written
