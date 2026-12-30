# Developer productivity with AI

# How I Use AI to Increase Engineering Throughput Without Producing Slop

The first month I introduced a generative coding assistant into my daily workflow, my output skyrocketed—and my code review rejection rate doubled. 

I was writing more lines per hour than ever before, but I was shipping subtle race conditions, off-by-one errors, and architectural drift. I had fallen into the autocomplete trap: accepting low-effort suggestions that looked syntactically correct but fundamentally misunderstood the domain.

Over hundreds of pull requests since then, I treated the tool less like a pair programmer that writes production code for me, and more like an ultra-fast junior engineer who requires precise specifications, strict boundaries, and non-negotiable verification. 

Here is the exact framework I use to get measurable velocity improvements while keeping the codebase maintainable.

---

## 1. The "Spec-First" Scratchpad Pattern

Letting a model guess business logic directly inside your active source files is a recipe for hallucinations. It lacks the broader context of your system, your conventions, and your database state.

Instead of writing a prompt inside an empty implementation file, I maintain a temporary markdown file called `task_spec.md` at the root of the workspace. Before writing a line of application logic, I build out a three-part specification:

1. **Context & Types**: The existing interfaces, database schemas, or API response types involved.
2. **Explicit Constraints**: Performance requirements, libraries allowed (and forbidden), and error handling strategies.
3. **Edge Cases**: Concrete scenarios that must return explicit errors.

### Example Spec Prompt:

```markdown
Role: Backend TypeScript developer working on our billing service.

Target: Create a function `reconcileUsageRecords(records: UsageRecord[], subscription: Subscription): ReconciliationResult`

Inputs:
- `records`: List of timestamped events. May contain duplicates.
- `subscription`: Contains plan tiers, allowances, and billing cycles.

Constraints:
- Do not import external date libraries; use native `Date`.
- Time complexity must remain O(N log N) or better.
- If a record timestamp falls outside the subscription billing cycle, skip it and append its ID to `skippedRecordIds`.

Output required:
- Pure function implementation only.
- Strict TypeScript types for any internal helpers.
```

By constraining the input parameters and defining what the function *cannot* do, you remove the model's freedom to guess. The resulting code requires minimal structural refactoring.

---

## 2. Test Generation as a Pre-Implementation Filter

The highest-leverage application of language models is not writing application code; it is expanding test coverage.

Once my interface is designed, I pass the interface and requirements to the model and ask for a complete suite of unit tests *before* writing the implementation. Because models excel at pattern generation, they are remarkably good at brainstorming combinatorial edge cases humans routinely skip: zero values, empty arrays, null bytes, string overflow, and unexpected timezone offsets.

My typical loop looks like this:

1. Define the input/output interface.
2. Ask the model for 8 to 12 unit tests using our existing test runner (e.g., `vitest` or `pytest`).
3. Prune the generated tests: delete redundant assertions and adjust assertions that misunderstand business logic.
4. Run the suite (all tests fail).
5. Write the implementation—partially assisted by the model—until the suite turns green.

This approach flips the hallucination problem on its head. If the model hallucinates an invalid assertion in a test, the test fails loudly during the first run. The cost of identifying a bad test is orders of magnitude lower than finding a subtle bug in production.

---

## 3. The Low-Value, High-Precision Tasks

I avoid using language models for deep architectural decisions or core domain models. Instead, I offload the tasks that require high syntactic precision but low strategic thought:

* **Regex generation with documentation**: Generating a regex pattern that matches specific RFC-compliant email strings or custom log formats, complete with commented explanations for every capture group.
* **Database migrations and mappers**: Writing the repetitive boilerplate needed to map a 3
