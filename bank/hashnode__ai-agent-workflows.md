# AI agent workflows

# The AI Agent Workflow That Replaced 6 Hours of Weekly Work (and the One Place It Still Breaks)

I spent four months building AI agent workflows before one actually stuck. The difference wasn't the model. It was the architecture.

Here's the workflow I now run for every client content pipeline, plus the specific failure mode I still haven't solved.

## The Problem With "Just Use an Agent"

Most agent demos show a single prompt that does everything: research, draft, fact-check, format, publish. That works in a demo. In production, it fails silently — you get a polished article with one wrong statistic buried on page three, and you won't catch it unless you read every word.

The fix is decomposition. I stopped asking one agent to do everything and started treating agents like junior employees: each one has a narrow job, a clear output format, and a human checkpoint before anything goes live.

## The Four-Stage Pipeline

### Stage 1: Research Agent

Job: gather raw material. Nothing else.

I give it a topic and a target audience. It returns a structured JSON object:

```json
{
  "key_claims": ["claim 1", "claim 2"],
  "sources": [{"url": "...", "quote": "...", "relevance_score": 0.92}],
  "contradictions": ["source A says X, source B says Y"],
  "gaps": ["no data found for Z"]
}
```

The `contradictions` and `gaps` fields are the critical part. They force the agent to flag uncertainty instead of smoothing it over. Without them, I got confident-sounding briefs that collapsed on inspection.

Time spent: 3 minutes to configure, 90 seconds to run.

### Stage 2: Draft Agent

Job: write the piece from the research brief. It gets the JSON from Stage 1 as context, plus a style guide document (tone, structure, word count, banned phrases).

Output: a markdown draft with inline citation markers like `[1]`, `[2]` that map to the sources in the research JSON.

I explicitly instruct it: "If a claim in the brief has no supporting source, do not include it. Flag it in a `needs_verification` section at the end." This single instruction cut my fact-checking time by roughly 60%.

### Stage 3: Review Agent

Job: check the draft against three criteria, each as a separate pass:

1. **Accuracy pass** — does every factual claim have a citation? Are the citations real URLs that resolve?
2. **Tone pass** — does it match the style guide? (I give it a 5-bullet rubric: no hype words, max 2 sentences per paragraph, etc.)
3. **Redundancy pass** — flag any paragraph that restates a previous point without adding information.

The review agent outputs a diff-style list of issues, not a rewritten draft. I don't let agents rewrite at this stage. Rewrites introduce new errors. The human (me) makes the actual edits from the issue list.

### Stage 4: Assembly Agent

Job: format the final draft for the target platform. This is pure mechanical work — converting markdown to platform-specific HTML, adding meta tags, generating a social snippet. No judgment required. I could script this, but an agent handles edge cases better, like table formatting that breaks in certain CMS fields.

## The Numbers

For a 1,500-word article:

- Research: 90 seconds
- Draft: 45 seconds
- Review: 30 seconds
- Assembly: 15 seconds
- Human editing from review issues: 25-40 minutes

Total agent time: ~3 minutes. Total human time: ~35 minutes. Previous manual process: ~4 hours. The savings come mostly from the research compilation and formatting — the writing itself still needs a human pass, which is correct. I'm not trying to eliminate human judgment, just reduce the parts where judgment isn't needed.

## The One Place It Still Breaks

**Cross-referencing across sources.** The research agent can find that Source A says 40% and Source B says 60%. It will flag this as a contradiction. But it cannot determine which figure is correct, or whether the two sources are measuring the same thing with different methodologies. That requires understanding context that the agent doesn't have.

My current mitigation: a `methodology_check` field in the research JSON where the agent notes the sample size and method for each source. Then I spend 5 minutes checking whether the disagreement is real or definitional. It usually is. But that 5 minutes is non-negotiable, and on two occasions I've caught the agent treating two incompatible studies as comparable.

## Tooling Notes

I run this on a mix of models. The research agent uses a model with strong web search integration. The draft and review agents use a model with a large context window — I need to pass the full research JSON plus style guide in a single prompt. The assembly agent can be a smaller, faster model since it's doing format conversion.

I orchestrate with simple Python scripts, not a framework. I tried two agent orchestration frameworks and found both added more complexity than they removed. A 200-line script with clear inputs and outputs is easier to debug than a framework's abstraction layer. Your mileage may vary if you're building for a team rather than solo.

## The Honest Trade-Off

The limitation I haven't solved: **agents don't know what they don't know.** The research agent confidently returns a `gaps` field, but it only flags gaps it can identify. If a relevant study exists that the agent's search didn't surface, the gap goes unflagged. This means the final article might be missing a significant counterpoint that a human researcher would have found.

My mitigation is a manual search step before I accept the research brief: I spend 10 minutes searching for terms the agent might have missed, particularly counter-arguments and negative results. This has caught three significant omissions in the last six months.

The trade-off is this: I've traded 4 hours of execution for 35 minutes of execution plus 15 minutes of verification. The verification is non-negotiable. Skip it and the failure mode isn't a bad article — it's a confident-sounding article with a wrong number that you published under your name.

## What I'd Do Differently Starting Over

1. **Start with the review agent, not the draft agent.** Knowing what your quality criteria are before you build the generation pipeline makes every subsequent stage better.
2. **Use JSON outputs for every inter-agent handoff.** Free-text handoffs lose information. Structured hand
