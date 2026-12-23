# Developer productivity with AI

# How I Actually Use AI to Ship Code Faster (Without Losing Quality)

I write production code for a living, and AI has changed how I work — but not in the way most demos suggest. The biggest gains didn't come from asking a chatbot to "build me an app." They came from shaving friction off the boring parts of my day: boilerplate, test scaffolding, refactoring, and reading code I didn't write.

Here's the workflow I've settled into after months of trial and error.

## Where the Time Actually Goes

Most developers don't spend their day writing novel algorithms. They spend it translating requirements into repetitive structure: routes, serializers, validation, tests, migrations. That's where AI pays off.

In my experience, three tasks consistently eat the most time:

1. **Writing tests for existing code.** Exploring branches, mocking dependencies, asserting edge cases.
2. **Refactoring across files.** Renaming concepts, splitting modules, updating call sites.
3. **Understanding unfamiliar code.** Tracing data flow in a service I didn't write.

AI helps most with (1) and (3), and surprisingly well with (2) if I supervise it.

## My Daily Workflow

I keep two modes of interaction open at all times: an inline completion assistant in my editor, and a chat panel for longer reasoning. I switch between them deliberately.

### Inline completion: the "typing assistant"

This is where 60% of my gain comes from. I treat it like advanced autocomplete, not an author.

- I write the function signature and a docstring describing intent.
- I let it propose the body.
- I accept only if I can read it and agree with every line.

A concrete example. I needed a function to normalize phone numbers to E.164 format. I wrote:

```python
def normalize_phone(raw: str, default_region: str = "US") -> str:
    """Return E.164 formatted phone number or raise ValueError."""
```

The completion gave me a full implementation using `phonenumbers`. I accepted it, then added two edge cases it missed: stripping whitespace and rejecting empty strings. Net result: about 4 minutes instead of 15.

The rule I follow: **never accept code I couldn't have written myself.** If I can't explain a line, I reject it.

### Chat: the "thinking partner"

For anything spanning multiple files, I paste the relevant code and ask targeted questions. Vague prompts waste time. Specific prompts work.

Bad: "Make this faster."

Good: "This query loops over users and calls get_profile per user. Show me a batched version using a single JOIN, and list the assumptions about null profiles."

I also use chat to generate test cases *before* I write the implementation. I paste the function signature and ask: "List 8 edge cases including boundary values and error paths." Then I write tests for those, and let the implementation follow.

That ordering — tests first, implementation second — is what keeps AI-assisted code honest.

## A Refactoring Workflow That Actually Works

Large refactors used to be risky. Now I do them in small, verified steps:

1. Ask AI to describe the current data flow in plain English. This catches my misunderstandings early.
2. Ask for a *plan* with file-level changes, not code. Review and adjust.
3. Execute one file at a time. Run tests after each.
4. Ask AI to review the diff against the plan. It's surprisingly good at catching missed call sites.

On a recent module split (one 900-line service into four), this cut my time from a full day to about three hours, with zero production regressions.

## The Honest Limitation

Here's the trade-off nobody advertises: **AI makes me faster at producing code, but it also makes it easier to produce code I don't fully understand.** That's dangerous in systems where correctness matters — payment flows, auth, data migrations.

My mitigation is simple but strict: any code touching money, permissions, or schema changes gets written by hand first, then AI is only allowed to suggest tests or documentation. I've broken this rule once. It cost me a weekend debugging a subtle off-by-one in a pagination cursor that looked perfectly reasonable.

The limitation isn't the tool. It's my own tendency to trust plausible-looking output. The fix is process, not better prompting.

## Rules I've Settled On

- **Scope it.** One function or one file per prompt. Big prompts produce big, wrong answers.
- **Read everything.** Accepting unread code is how bugs compound.
- **Tests are the contract.** If I can't test it, I don't generate it.
- **Keep secrets out.** I never paste credentials, customer data, or private keys. For sensitive repositories I run a local model instead of a hosted one.
- **Blame myself.** If AI-generated code breaks in production, that's my bug. The tool doesn't ship code; I do.

## Closing Thought

AI didn't make me a 10x developer. It made me a 1.5x developer who spends less time on mechanical work and more time on design. That's a smaller claim, but it's real, repeatable, and it compounds. The developers who get the most out of it aren't the ones with the cleverest prompts — they're the ones with the discipline to say "no" to output that almost works.
