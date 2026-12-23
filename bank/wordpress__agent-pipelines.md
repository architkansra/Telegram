# Agent pipelines

# Agent Pipelines: What Actually Worked When I Chained LLMs Together

I spent three months last year rebuilding a research assistant that used to be one giant prompt. The single-prompt version worked about 60% of the time. After I split it into a pipeline of four specialized agents, accuracy jumped to 89%, but my average response time went from 4 seconds to 11 seconds and my token bill tripled. Whether that trade is worth it depends entirely on what you're building, and most tutorials skip that part.

An agent pipeline is just a sequence (or graph) of LLM calls where each node has a narrow job and passes structured output to the next. Instead of asking one model to search, summarize, verify, and format, you ask four models to each do one thing. The idea is sound. The execution is where people lose money.

## The shape that worked for me

My research pipeline has four stages:

1. **Planner** — takes a question, outputs a JSON list of 3-5 sub-questions
2. **Retriever** — runs each sub-question against a vector store (I use Qdrant), returns top 5 chunks per question
3. **Synthesizer** — reads all chunks, drafts an answer with inline citations
4. **Verifier** — checks every citation against the source chunk, flags unsupported claims

Each stage is a separate function call with its own system prompt and temperature. Planner runs at 0.2. Synthesizer at 0.4. Verifier at 0.0. That temperature discipline matters more than any framework choice.

The verifier rejects roughly 15% of synthesizer outputs. When it does, I re-run the synthesizer with the rejected claims highlighted and a stricter prompt. That retry loop costs about $0.003 per question in GPT-4o-mini tokens. Worth it — the final answer's hallucination rate dropped from 12% to under 2%.

## The framework trap

I've used LangChain, CrewAI, and the OpenAI Agents SDK. All three work. None of them saved me meaningful time. LangChain's abstractions made debugging harder because errors surfaced three layers deep. CrewAI is pleasant for prototyping but its default retry behavior masked failures — I once had an agent silently retry 40 times before returning garbage. The OpenAI Agents SDK is the simplest of the three and has the least magic, which is why I currently use it.

My actual pipeline is about 300 lines of plain Python. No framework. Just functions, a dict passed between them, and explicit error handling. I can read the whole thing in five minutes. That's worth more than any abstraction.

## Where pipelines genuinely beat single prompts

- Tasks with a verifiable intermediate step (anything where you can check the output before it feeds forward)
- Tasks where different stages need different tools (search vs. code execution vs. formatting)
- Tasks where you want to swap models per stage (cheap model for planning, expensive model for synthesis)

## Where they don't

Pipelines add latency proportional to the number of serial stages. Four stages at 2 seconds each is 8 seconds minimum. For a chat interface, users notice anything over 3 seconds. For a batch job running overnight, nobody cares.

They also multiply failure modes. A single prompt has one way to fail. A four-stage pipeline has at least four, plus the failure modes of the handoffs between them. I now log every intermediate output to a file. Without that, debugging is guesswork.

## The honest limitation

Here's the trade-off I don't see discussed enough: pipelines make your system more accurate but less observable in aggregate. When accuracy drops, you now have four places to look instead of one. I spent two weeks last month chasing a regression that turned out to be the planner producing slightly worse sub-questions after a model update. In a single prompt, I'd have noticed immediately. In a pipeline, the synthesizer compensated and the verifier approved, so the failure only showed up in user feedback.

The fix was adding a small eval suite — 50 questions with known-good answers, run weekly. It catches regressions the verifier misses because it checks end-to-end quality, not just citation accuracy. Setting that up took a weekend. It has saved me at least three incidents since.

## Concrete numbers from my setup

- Cost per question: $0.008 (planner $0.0003, retriever embedding $0.0001, synthesizer $0.006, verifier $0.0015)
- Average latency: 9.2 seconds end to end
- Accuracy on eval set: 89% (up from 61% single-prompt)
- Hallucination rate: 1.7% (down from 12%)
- Monthly spend at ~1,000 questions/day: roughly $240

## What I'd do differently

Start with a single prompt. Add a verifier stage only when you have evidence that hallucinations are a real problem for your use case. Add planning only when questions are complex enough that the model genuinely fails without it. Most pipelines I've seen have too many stages added speculatively, and each one is a place for things to break.

If you build one, log everything. Every intermediate output, every retry, every rejection reason. The pipeline will fail in ways you didn't predict, and without logs you'll spend days reproducing them.
