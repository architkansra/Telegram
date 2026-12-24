# AI workflows

# AI Workflows: Building Systems That Actually Work

When I first started automating tasks with AI, I treated it like a magic wand—just point and click. That approach burned me twice before I learned better. Now I build AI workflows the same way I'd design any other system: start small, measure everything, and iterate based on real data, not assumptions.

The tool stack I actually use daily includes Claude for code review and documentation, ChatGPT for brainstorming, and a handful of smaller models running locally for specific tasks like parsing invoices or extracting data from PDFs. I keep everything in a simple folder structure with version-controlled prompts stored as markdown files. It's not sexy, but when something breaks at 11 PM, I need boring reliability over clever architecture.

Here's how I set up my current workflow for content creation:

## Step 1: Input Processing
I dump raw materials into a structured directory. Each piece gets a unique ID, timestamp metadata, and source tags. Simple bash scripts rename files and update a master index. I use `ripgrep` for searching and `fzf` for fuzzy finding when I need to pull specific assets.

## Step 2: Initial Draft Generation
For writing, I prompt Claude with a clear structure: "Write a 1200-word article about X for a technical audience. Include three concrete examples, explain the underlying mechanism, and end with actionable next steps." I always specify length and tone upfront—that's where most people waste time.

## Step 3: Multi-Stage Review
First pass: I let a local Llama model check for obvious errors. Second pass: I run the text through a readability analyzer and trim anything scoring below 60 on the Flesch-Kincaid scale. Third pass: I manually read it aloud. If I stumble, I rewrite that sentence.

## Step 4: Output Formatting
I pipe everything through a series of markdown processors that handle code syntax highlighting, link validation, and image optimization. ImageMagick takes care of thumbnail generation with consistent sizing and watermarks.

## Step 5: Deployment Pipeline
A simple GitHub Action triggers when I merge to main. It builds the final HTML, pushes to my static site host, and sends me a Slack notification with the live URL. No fancy CI/CD platform—just Git hooks and shell scripts that do one thing well.

The biggest limitation I've learned to accept? AI workflows aren't fire-and-forget. They require constant calibration. When OpenAI changed their token limits or when Claude updated their reasoning patterns, half my prompts stopped working. I've built monitoring scripts that flag when outputs drop below quality thresholds, but ultimately I check results manually. Automation saves hours, but it doesn't replace judgment.

My current system generates about 15 pieces of content per week with roughly 2 hours of daily maintenance. That's 70% less time than my old manual process, but it took three iterations to get there. The key was treating each component as replaceable rather than perfect. When I find a better tool, I swap it in without rebuilding everything around it.

What works for me might not work for you. Start with one task, document your prompts, and measure the time savings. Then expand outward. The goal isn't building the most sophisticated AI stack—it's creating something reliable enough that you forget it's there until you need it.
