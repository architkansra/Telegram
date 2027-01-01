# Developer productivity with AI

# How I Use AI to Cut My Coding Cycle in Half  

I’ve been writing production code for more than a decade, and the single biggest shift in my day‑to‑day velocity came from treating an AI assistant as a *pair‑programmer* rather than a magic wand. Below is the exact workflow I follow, the tools I rely on, the measurable gains I’ve seen, and the one trade‑off I still negotiate every sprint.

---

## 1. The baseline before AI  

| Activity | Time spent per feature (average) |
|----------|-----------------------------------|
| Scaffold project structure | 20 min |
| Write boilerplate CRUD endpoints | 35 min |
| Draft unit tests | 25 min |
| Refactor & lint | 15 min |
| **Total** | **≈ 95 min** |

These numbers come from a personal time‑tracking sheet I kept for three months across two micro‑services.

---

## 2. Toolchain I actually run  

| Tool | Role in the loop | Why I keep it |
|------|------------------|---------------|
| **GitHub Copilot (IDE‑integrated)** | Inline code generation, test scaffolding | Works inside VS Code / JetBrains without context switching |
| **Cursor (AI‑first editor)** | Whole‑file refactors, multi‑file reasoning | Handles larger refactors that Copilot’s line‑by‑line view misses |
| **Tabnine (local model)** | Offline completions for proprietary code | Keeps sensitive logic off external servers |
| **Pre‑commit hooks (eslint, black, gofmt)** | Enforce style before AI output lands | Guarantees the generated code passes CI without extra passes |

All four run locally or on my machine; I never ship a prompt to a public endpoint for code that touches production data.

---

## 3. Step‑by‑step workflow  

### 3.1. Define the contract first  
```markdown
# Feature: User‑profile update endpoint
- Input: PATCH /api/v1/users/:id
- Body: { "displayName": string, "avatarUrl": string? }
- Output: 200 { "id": uuid, "displayName": string, "avatarUrl": string? }
- Validation: displayName ≤ 50 chars, avatarUrl must be a valid HTTPS URL
```
Writing the contract in plain markdown forces me to think about the API surface before any code appears.

### 3.2. Prompt the assistant for the scaffold  
In Copilot’s chat pane I type:

> “Generate a NestJS controller, service, and DTO that implement the contract above. Use class‑validator decorators for validation. Follow the existing folder layout `src/modules/users`.”

The assistant returns a **complete folder** (controller, service, DTO, module registration) in ~8 seconds.

### 3.3. Review & tighten  
I run the generated files through the pre‑commit hooks. Typical fixes:
- Missing `PartialType` on the update DTO (1 min)
- Import path alias mismatch (30 sec)

### 3.4. Ask for unit tests  
Prompt:  

> “Write Jest unit tests for the service covering happy path, validation error, and not‑found error. Mock the repository with an in‑memory map.”

Result: ~30 lines of test code, 90 % coverage on the new service.

### 3.5. Run the test suite  
```bash
npm test -- --testPathPattern=users
```
All green in ~12 seconds.

### 3.6. Commit & push  
```bash
git add src/modules/users
git commit -m "feat(users): add profile update endpoint with validation"
git push
```
CI passes on the first run because the pre‑commit hooks already enforced lint/format.

---

## 4. Measured impact  

| Activity | Time after AI (average) |
|----------|--------------------------|
| Scaffold project structure | 3 min (Copilot + Cursor) |
| Write boilerplate CRUD endpoints | 7 min (prompt + review) |
| Draft unit tests | 4 min (prompt + review) |
| Refactor & lint | 2 min (pre‑commit) |
| **Total** | **≈ 16 min** |

**Result:** ~83 % reduction in wall‑clock time for a typical CRUD feature. The same pattern repeats for GraphQL resolvers, database migrations, and OpenAPI spec generation.

---

## 5. The honest limitation  

**Hallucinated APIs.**  
Even with a tight contract, the model occasionally invents a method that doesn’t exist in the current library version (e.g., `repository.findOneOrFail` on a custom TypeORM wrapper). I catch these during the review step, but they still cost a minute or two per feature. The mitigation is simple: **never accept a generated import without confirming it resolves in the local `node_modules`**. This extra verification step is the only non‑automated gate in the pipeline.

---

## 6. When the workflow *doesn’t* apply  

- **Highly algorithmic code** (e.g., custom graph traversals, cryptographic primitives). The assistant tends to produce generic loops that miss edge‑case optimizations.
- **Domain‑heavy business logic** where the rules live in a spreadsheet or a product spec that the model cannot see. In those cases I write the core logic myself and only ask AI for surrounding boilerplate.

---

## 7. TL;DR checklist for the next feature  

1. Write a **markdown contract** (inputs, outputs, validation).  
2. Prompt **Copilot** for the scaffold; prompt **Cursor** for cross‑file refactors.  
3. Run **pre‑commit hooks** automatically.  
4. Ask for **unit tests** targeting the contract’s happy/error paths.  
5. Execute the test suite; **commit only on green**.  
6. **Verify every import** resolves locally before merging.

Follow the list and you’ll consistently land in the 15‑20
