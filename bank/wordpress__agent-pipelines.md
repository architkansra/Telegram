# Agent pipelines

# How I Chain AI Agents Into a Pipeline That Actually Ships Work

I spent three months running agents one at a time. Each run was a single prompt, a single output, then me copying text between tabs. It felt productive because the outputs looked impressive. But nothing shipped. The moment I stopped treating agents as chatbots and started treating them as stages in a pipeline, output became artifacts I could actually use.

Here is the exact pipeline I run weekly.

## The Five Stages

I use five stages, always in this order: **Intake, Plan, Execute, Verify, Publish.** Each stage is a separate agent with its own prompt, its own context window, and its own output schema. No stage sees another stage's internal reasoning. They only exchange structured handoff files.

### Stage 1: Intake

Input is a raw idea, a keyword, or a client brief. The Intake agent's only job is to convert chaos into a structured spec.

Its prompt constrains it to output JSON:

```json
{
  "topic": "",
  "audience": "",
  "primary_keyword": "",
  "word_count_target": 0,
  "must_include": [],
  "must_avoid": [],
  "cta": ""
}
```

I cap the temperature at 0.3 here. Creativity at this stage produces drift. I want literal extraction, not invention. If the input is too vague to fill every field, the agent outputs a field called `needs_clarification` with a list of questions, and the pipeline stops until I answer them.

### Stage 2: Plan

The Plan agent reads only the Intake JSON. It produces an outline with H2 headings, bullet points under each, and a one-sentence intent per section. I enforce a hard limit: no section outline may exceed 120 words. This keeps the plan tight and prevents the Execute stage from rambling.

I also require the Plan agent to flag which sections need external facts versus which can be written from the spec alone. This single flag cut my fact-checking time by roughly 60 percent.

### Stage 3: Execute

This is where most people stop, and it is the stage most prone to failure. I run Execute not as one prompt but as a loop: one section per call. Passing the full outline into a single generation produced coherent but shallow text. Section-by-section generation with the outline and the Intake spec as context gives each part enough room to develop.

I set max tokens to 1,200 per section. If a section needs more, I split it. I have never had a good result from a section over 1,500 tokens in a single pass.

### Stage 4: Verify

The Verify agent receives the finished draft plus the original Intake spec. Its prompt is adversarial: find every claim that cannot be traced to the spec or to a general verifiable fact. It outputs a list of flagged sentences with a reason for each flag.

I review every flag manually. Roughly one in four is a false positive. That is acceptable. The agent catches genuine hallucinations I would have missed, especially invented statistics and attributed quotes that never existed.

### Stage 5: Publish

Publish is a formatting agent. It applies markdown conventions, inserts the CTA from the Intake spec, and outputs a final file. No thinking happens here. This stage exists so that I never manually paste or format anything. If Publish fails, it is always a formatting bug, never a content bug.

## The Handoff Problem

The hardest part was not any single agent. It was the handoff between them. Early versions passed full conversation histories forward. Context ballooned, costs climbed, and later stages lost focus on the original goal.

The fix was aggressive summarization at every boundary. Each stage outputs only its defined schema. Nothing else travels forward. I store the full text of each stage's output in a local folder for my own records, but the next stage receives only the clean handoff.

## Tools and Cost

I run this on a combination of API calls and a local script that orchestrates the file passing. The orchestration script is about 80 lines of Python. Total cost per finished 1,500-word article is under two dollars. Before the pipeline, I was spending more than that in API calls alone on single-shot generations that needed three rounds of revision.

## The Honest Limitation

This pipeline works because I constrain it heavily. The moment I relax a schema or raise a token limit to save time, quality drops. The pipeline is slower than a single prompt. It is not magic. It is discipline applied repeatedly. If you are not willing to review the Verify stage output every single time, the pipeline will eventually publish something wrong, and you will not know until a reader points it out.

The agents do the work. You still do the judgment.
