# AI tools for passive income

# How I Built a $400/Month Content Pipeline Using AI Tools (And Where It Breaks)

I've been running a small portfolio of niche websites and digital products for three years. For the first two, I wrote everything myself. Last year I started systematically integrating AI into the workflow. The result: content output tripled, revenue grew from ~$150 to ~$400 monthly, and I spend about 60% less time at the keyboard.

Here's the actual stack, the numbers, and where it still falls short.

## The Stack That Actually Works

**Ideation & Research**
- **Ahrefs** ($99/mo) — keyword difficulty, search volume, competitor gaps
- **AnswerThePublic** (free tier) — question clusters around seed terms
- **Custom Python script** — pulls "People Also Ask" data for 500+ keywords nightly, stores in PostgreSQL

**Drafting**
- **Claude 3.5 Sonnet** (API, ~$0.003/1K tokens) — long-form articles, 2,000-3,500 words
- **GPT-4o** (API) — product descriptions, comparison tables, FAQ sections
- **Local Llama 3.1 70B** (via Ollama) — first-pass outlines, zero cost after hardware

**Editing & Polish**
- **Grammarly Business** ($15/mo) — catches the weird AI phrasing patterns
- **Custom style guide checker** (Python + spaCy) — enforces my voice rules: no "delve," no "tapestry," active voice > 85%, sentences < 25 words average

**Publishing**
- **WordPress REST API + custom scheduler** — pushes 3-5 articles/week across 4 sites
- **IndexNow API** — instant Bing/ Yandex notification
- **Manual GSC submission** for the 2 money pages per site

## The Workflow (Concrete Steps)

```
Monday 7am: Run keyword script → outputs 20 prioritized topics
Monday 8am: Feed top 5 to Claude with prompt template (see below)
Monday 9am: Review drafts, fact-check claims, add screenshots/data
Tuesday: Edit pass 1 (Grammarly + style checker)
Wednesday: Edit pass 2 (human read-aloud)
Thursday: Schedule + push to WP
Friday: Internal linking audit (custom script finds orphan pages)
```

**My Claude prompt template** (refined over 200+ articles):

```
Write a 2,500-word guide on [TOPIC] for [SPECIFIC AUDIENCE].
Structure: Problem → Why existing solutions fail → Step-by-step solution → 
Common mistakes → FAQ (8 questions) → Next steps.
Tone: Practitioner who's done this. Use "I" statements. Include specific 
numbers, tool names, prices. No fluff. No "in today's world." 
Target keyword: [KEYWORD] — use naturally 3-4 times.
```

## Real Numbers From My Sites

| Metric | Before AI | After AI (6 months) |
|--------|-----------|---------------------|
| Articles/month | 8 | 28 |
| Avg. word count | 1,800 | 2,600 |
| Time/article | 4.5 hrs | 1.8 hrs |
| Monthly revenue | $150 | $420 |
| API costs/month | $0 | $45 |
| Total tool costs/month | $114 | $159 |

The revenue jump isn't purely from volume. Longer, better-structured articles rank for more long-tail keywords. Three of my top 10 earning pages are AI-drafted, human-edited pieces targeting "how to [specific technical task]" queries.

## Where It Breaks (The Honest Limitation)

**AI cannot do original research.** 

If a topic requires:
- Running actual experiments and reporting real results
- Interviewing practitioners
- Analyzing proprietary data
- Testing 5 competing tools side-by-side for 30 days

...AI hallucinates plausible-sounding nonsense. I learned this the hard way on a "best email marketing software" comparison. The AI invented pricing tiers that didn't exist, missed a major feature launch, and confidently stated one tool had "no API" when it had a robust one.

Now: I only use AI for topics where I already have domain knowledge and can verify every claim. For true reviews and comparisons, I still do the work myself — or hire a specialist.

## The Economics Don't Work For Everyone

Break-even analysis for a new site:
- Tool stack: ~$160/mo
- Domain + hosting: ~$15/mo
- **Need $175/mo revenue to cover costs**

At current RPMs ($15-25 for my niches), that's 7,000-12,000 monthly sessions. Most new sites take 8-14 months to hit that. If you're starting from zero, the tooling is a net loss for the first year.

## What I'd Tell My Past Self

1. **Build the keyword database first.** Six months of Ahrefs data before writing a single AI article.
2. **Create a "human checkpoint" that can't be automated.** Mine: reading every draft aloud. Catches 90% of AI voice leaks.
3. **Track which AI-drafted pages actually earn.** My top performer: a 3,200-word technical tutorial. My worst: "ultimate guide" listicles. Double down on the former.
4. **Don't automate publishing entirely.** Manual GSC submission for money pages gets them indexed 2-3 days faster. That compounds.

---

The pipeline isn't passive. It's *leveraged*. I still work 10-12 hours/week on it. But those hours now produce 3x the assets, and the assets compound. If you have existing domain knowledge and some traffic, the math works. If you're starting from scratch, build the foundation manually first.
