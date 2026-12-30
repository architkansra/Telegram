# Developer productivity with AI

# How I Actually Use AI to Write Software Faster (Without Wrecking Code Quality)

My editor autocompletes roughly 35% of the characters in my pull requests, but typing speed was never the bottleneck in software engineering. The bottleneck has always been context switching, syntax recall, and the mechanical translation of intent into syntax.

Over the past few years of integrating language models into my day-to-day development workflow, I have watched my habits shift. I do not let an assistant design distributed systems or write domain models unprompted, but treating an LLM like an over-caffeinated junior engineer with instant recall of every standard library has made me substantially faster.

Here is the exact framework I use to extract genuine productivity from developer AI tools while keeping technical debt under control.

---

## 1. The High-Leverage Tasks

Most developers try to generate entire features with a single prompt, get a broken mess, and decide the tool is useless. The real productivity multiplier lives in discrete, high-context utility tasks.

### Generating Type Definitions and Validation Schemas
Writing runtime validation schemas is repetitive work. If I have an existing SQL table or JSON payload, writing the corresponding Zod schema or TypeScript interface by hand is a waste of time.

Instead of writing it manually, I pipe the raw schema or response directly into my editor's inline assistant:

```sql
-- Input: SQL Table
CREATE TABLE user_profiles (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    account_id UUID NOT NULL REFERENCES accounts(id),
    display_name VARCHAR(64) NOT NULL,
    metadata JSONB DEFAULT '{}'::jsonb,
    is_active BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);
```

**Prompt:**  
`Convert this SQL table into a Zod schema. Ensure nullable fields match, use strict UUID validation, and infer the TypeScript type.`

The resulting output is 99% correct on the first pass, saving three to five minutes of tedious keystrokes and catching types I might have lazily marked as `any`.

### Writing Deterministic Unit Tests
Writing tests for pure functions is the highest-ROI application of AI autocomplete. Pure functions have explicit inputs and explicit outputs—ideal constraints for a model.

When I finish writing a parser, a string manipulator, or a math utility, I feed the function into the model and ask for edge cases:

* Null and undefined values
* Empty collections and zero-length strings
* Max integer boundaries
* Ill-formed UTF-8 inputs

The model routinely generates parameterized tests (using tools like `test.each` in Vitest or `pytest.mark.parametrize`) covering edge cases that would have taken me twenty minutes of manual typing to map out.

### Translating Query Dialects and Complex Regex
Writing a complex regular expression or translating a Postgres query into an equivalent Elasticsearch query used to mean digging through documentation and testing in isolation for an hour. 

Now, I write the plain English requirements:
> "Write a PCRE regular expression that extracts the domain name from an email address only if it does not belong to a list of disposable domains (.temp, .fake), ignoring subdomains."

I still test the output on Regex101, but the initial draft takes four seconds instead of fifteen minutes.

---

## 2. The Golden Rule: Inverted Context

The primary reason AI completions fail is lack of context. If you open a blank file and ask for a complete service, the model guesses.

Instead, I work in what I call **Inverted Context**:

1. **Write the interfaces and types first.** Define your inputs, outputs, errors, and database contracts yourself. 
2. **
