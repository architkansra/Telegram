# AI agent workflows

# I Built Three AI Agent Workflows That Actually Ship Work — Here's the Architecture That Survived

I spent the better part of a year wiring up LLMs to do real tasks for my freelance clients: invoice extraction, client intake, and a research bot that drafts first-pass literature summaries. Most of what I tried broke in production. What follows is the architecture that stopped breaking, with numbers from my own logs.

## The pattern that failed first

My first attempt was a single long prompt that said "you are an agent, plan and execute these steps." It worked in demos and collapsed on real inputs. Three failure modes showed up repeatedly:

- **Tool hallucination**: the model would invent a function name like `get_customer_record` that did not exist in my registry, then confidently report success.
- **Lost context**: after four or five tool calls, the model forgot the original goal and started answering a different question.
- **Silent partial failure**: a step would error, the model would improvise a plausible-sounding result, and I would only catch it when a client complained.

I rebuilt around a state machine instead of a prompt. That single change fixed most of it.

## The architecture I settled on

Every workflow I ship now has four components, wired in this order:

1. **A typed tool registry.** Each tool is a Python function with a Pydantic input schema. No free-form strings. If the model passes `{"client_id": "abc"}` and the schema expects an integer, the call fails before it reaches business logic.
2. **An explicit state object.** A dataclass holding `goal`, `steps_completed`, `tool_results`, `open_questions`, and `final_answer`. The model never holds state in its own context window; I inject only the relevant slice each turn.
3. **A router that decides the next action.** Not the model. The router reads state and picks from a small enum: `CALL_TOOL`, `ASK_USER`, `RETRY`, `FINISH`. The model only fills in the arguments.
4. **A verifier pass.** A second, cheaper model call that checks the final answer against the original goal and the tool results. It returns `pass` or a specific objection.

This is basically LangGraph's mental model, but I run it with plain Python and a 200-line state machine. Frameworks helped me learn; in production I wanted control over retries and logging.

## Workflow one: invoice extraction (the boring one that pays)

Input: PDF invoice. Output: structured row in a spreadsheet with vendor, date, line items, total, tax.

- Tool registry: `extract_text(pdf)`, `parse_table(text)`, `lookup_vendor(name)`, `write_row(dict)`.
- State tracks which invoices in the batch are done.
- Router rule: if `lookup_vendor` returns no match, state becomes `ASK_USER` with a draft email. I do not let the model guess the vendor ID.
- Verifier checks: total equals sum of line items, tax matches known rate for that jurisdiction, date parses.

Numbers from three months of running this for two clients: 1,840 invoices processed, 12 required human review (0.65%), average cost $0.014 per invoice using a mid-tier model for extraction and a small model for verification. The previous manual process took roughly four minutes per invoice.

The honest limitation: vendor name normalization is fragile. "Acme Corp." and "ACME CORPORATION" still occasionally create duplicate vendor records. I have a fuzzy-match step, but it is rule-based and I tune it by hand every quarter.

## Workflow two: client intake

A new lead fills out a form. The agent drafts a qualification summary and suggested next action for my inbox.

- Tools: `fetch_form(id)`, `search_crm(email)`, `draft_email(context)`, `create_task(title, due)`.
- The model does not send email. It drafts. I approve in a separate step that takes me about 90 seconds per lead.
- Router forces `ASK_USER` whenever the lead's budget field is missing or under a threshold I set per service line.

This one ships roughly 80% of leads through without me touching the keyboard beyond approval. The remaining 20% escalate because they are genuinely ambiguous, and I would rather escalate than hallucinate a confident recommendation.

## Workflow three: research summarizer

Given a topic and a list of paper abstracts, produce a structured summary with citations.

- Tools: `fetch_abstract(doi)`, `extract_claims(text)`, `check_contradiction(claims_a, claims_b)`, `format_summary`.
- The verifier here is the expensive part. It re-reads every cited claim against the source abstract and flags mismatches. I run it on a stronger model because citation errors are the one failure mode clients actually notice.
- Cost: about $0.40 per ten-paper summary. Acceptable because the alternative is two hours of reading.

## Three rules I wish I had learned earlier

1. **Log the state, not the prompt.** When something breaks at 2 a.m., the state object tells you exactly what the model saw. The prompt does not.
2. **Make tools fail loudly.** Return structured errors with a `recoverable: bool` field. If the model sees a clean error, it routes to retry or ask. If it sees silence, it hallucinates.
3. **Cap iterations.** My router has a hard limit of 12 steps per task. Anything past that goes to a human. I have hit the cap four times in a year, and each time the task was genuinely ill-specified.

## The trade-off I live with

This architecture is slower to build than a single prompt. A new workflow takes me roughly two days of careful schema work and testing before it is safe to run on client data. The payoff is that I stop getting 3 a.m. messages about a bot that sent the wrong invoice to the wrong vendor. For my volume, two days of build time buys back roughly thirty hours a month of cleanup. That math works for me.

If you are building one of these, start with the invoice-shaped problem in your own business. It is boring, the success criteria are unambiguous, and the failure modes teach you everything you need before you touch anything customer-facing.
