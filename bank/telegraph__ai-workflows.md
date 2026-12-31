# AI workflows

# My Timeless AI Workflow for Reliable Content Creation

I've refined this AI workflow over years of generating content for diverse clients, and it remains consistently effective regardless of external shifts. The core structure avoids fleeting trends by focusing on fundamental principles: precision, verification, and human oversight. Here’s exactly how I execute it, with concrete details that won’t age poorly.

**Step 1: Define the brief with surgical precision**  
Before touching any tool, I draft a 5-point brief with measurable constraints. For example:  
- Target length: 300 words ±15% (I count words in a dedicated text editor)  
- Audience: "General readers with no technical background" (verified by checking 3 past articles for similar phrasing)  
- Key requirement: Include 1 statistic from a .gov or .edu source (e.g., USDA 2022 report)  
- Output format: Plain text with 1-sentence conclusion, no bullet points  
- Critical constraint: Avoid all passive voice constructions  

**Step 2: Craft the prompt using a reusable template**  
I never improvise prompts; I adapt a single framework that enforces consistency:  
> "You are a [role: e.g., agricultural policy journalist] writing for [audience: e.g., home gardeners]. Produce exactly [word count] words on [topic: e.g., soil health benefits of crop rotation]. Use 1 verified statistic from a 2015-2023 .gov/.edu source. Maintain active voice throughout. Conclude with a 10-word actionable tip for non-experts. Never exceed [word count]."

This template eliminates ambiguity — I’ve used variations of it for 3+ years across niches like finance and education. The specificity prevents generic outputs that require extensive editing.

**Step 3: Execute with local tools for control**  
I run prompts through Ollama on my machine (not cloud APIs) using the Llama 3 8B model. Why local? Cloud services introduce unpredictable latency and cost spikes, and I need full control over input/output. For verification, I:  
- Cross-check statistics against 2 sources (e.g., USDA ERS database + Google Scholar)  
- Run outputs through Hemingway App to simplify reading level (target: Grade 8)  
- Manually audit 10% of sentences for passive voice (using Word’s grammar check)  

**The honest trade-off**  
This workflow adds 15-20 minutes of manual review per article — primarily verifying statistics and sentence structure. While cloud-based alternatives save time upfront, they create hidden risks: API rate limits disrupt my rhythm, and outsourced verification often misses subtle inaccuracies (e.g., misattributed stats). I prioritize reliability over speed because my clients demand zero factual errors, and a single mistake damages trust more than delayed delivery.

This process works because it treats AI as a drafting tool, not a decision-maker. The constraints I build in — word counts, source requirements, voice checks — remain relevant whether read in 2024 or 2034. The only variable is the time spent on verification, which I consider non-negotiable for professional output.
