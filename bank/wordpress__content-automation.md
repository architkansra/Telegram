# Content automation

# The Unchanging Mechanics of Content Automation

I've built systems that generate hundreds of posts monthly for niche affiliate sites, using a process refined over seven years. The core workflow remains identical whether writing about vintage camera repair or sustainable home insulation — the context shifts, but the structural principles don't.

My standard pipeline begins with a seed keyword and three mandatory inputs: a 500-word research document (manually compiled from authoritative sources), a specific target word count (typically 800-1200 words), and a defined conversion goal (e.g., "include exactly two product recommendation links with commercial intent"). I use WordPress's native block editor with the Advanced Custom Fields plugin to enforce these parameters programmatically.

For topic generation, I maintain a rotating library of 200 evergreen topic buckets. When creating new content, I select one bucket at random — like "home office ergonomics" or "organic gardening troubleshooting" — and drill down using semantic LSI terms from my pre-compiled spreadsheet. Each topic must pass a 30-second manual review to ensure it avoids temporal markers (e.g., "2024 trends" is rejected; "timeless techniques" is accepted).

The automation layer uses a custom Python script that interfaces with WordPress's REST API. It ingests the research document and parameters, then executes a four-step generation process:  
1. Structural mapping: Converts the research outline into H2/H3 hierarchies using a weighted term-frequency algorithm  
2. Sentence assembly: Generates 3-5 sentence variants per section using a fine-tuned GPT-3.5 model with strict output constraints  
3. Human-in-the-loop validation: I review 100% of generated paragraphs for factual accuracy, spending 8-12 minutes per 500-word batch  
4. SEO calibration: Adjusts keyword density to 0.8-1.2% using Yoast SEO's real-time analysis via API  

My most reliable tool is a modified version of the "Content Gap Analyzer" plugin. It compares top 10 ranking pages for the target keyword against my draft, highlighting missing semantic concepts (like "ergonomic chair lumbar support" in office chair content). I've added a manual step where I physically check 3 competitor pages weekly to prevent algorithmic blind spots.

The critical limitation? Speed versus accuracy. At maximum efficiency, I can produce 4-5 polished posts daily. But rushing the human validation step causes factual drift — last month, I missed that "organic" in gardening content had shifted from "certified pesticide-free" to "low-chemical" in three major horticulture databases. Correcting this required rewriting 17 posts and retraining my LSI term weighting.  

No system replaces deliberate human oversight. I schedule validation blocks at 9 AM and 3 PM daily — times when my fact-checking focus is highest. The trade-off is clear: automation handles scale, but human precision maintains credibility. This balance ensures the content remains evergreen, whether read tomorrow or five years from now.
