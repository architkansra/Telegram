# AI agents tee design

# Designing T-Shirts With AI Agents: My Working Workflow

I've been selling print-on-demand tees for a while now, and about eight months ago I shifted most of my design pipeline over to AI agents. The shift cut my per-design time from roughly two hours down to about fifteen minutes, and my catalog grew from twelve designs to over ninety without hiring help. Here's the exact workflow I run, the tools I use, and the one trade-off I keep hitting.

## What an AI Agent Actually Does in My Pipeline

An AI agent, in my setup, is a chained system that takes a short brief and produces a print-ready asset. I don't mean a single prompt into an image generator. I mean a sequence: a text agent writes three prompt variations, an image agent renders them, a background-removal agent cleans the edges, and a sizing agent exports the file at the dimensions my print provider requires. Each step hands off to the next without me touching anything until the final review.

My stack: a custom GPT-style agent for briefs and prompts, Midjourney v6 for generation, remove.bg for cleanup, and a small Python script that resizes and renames files. Total software cost runs about $45 per month.

## The Brief I Feed the Agent

I keep briefs to four lines. More than that and the outputs get muddy.

```
Niche: outdoor hiker, minimal line art
Mood: calm, earthy
Text: none on the shirt
Placement: front chest, 12 inch wide
```

The agent then returns three prompt variations. I pick one, sometimes two. I've found that asking for exactly three options forces variety without burying me in choices. When I asked for ten, I'd spend longer picking than designing.

## Generation Settings That Actually Matter

For tees, resolution is the first thing to get right. My print provider wants 4500 x 5400 pixels at 300 DPI for a standard front print. Midjourney's default output is far smaller, so I run everything through an upscaler before it leaves the agent chain. I use Topaz Gigapixel for that step; it adds about forty seconds per image and costs nothing extra since I own the license.

The second setting is background. I generate on a plain white background every time. Trying to generate transparent backgrounds directly costs me more cleanup time than just removing a white background with remove.bg, which handles the edges cleanly in about five seconds.

The third is color count. For direct-to-garment printing, I limit designs to six colors or fewer. More than that and the print gets muddy on soft fabrics. I state this in the brief and the agent adds it to the prompt.

## The Review Step I Never Skip

Here's the honest limitation: AI agents are confident. They will hand you a design with a misspelled word in a badge, or a mountain range that mirrors itself oddly, or a tree that has seven branches on one side and two on the other. The agent doesn't know these are wrong. It just hands you the file.

So I added a manual review gate. Every design sits in a folder called "pending review" for at least twenty-four hours before I approve it. I come back with fresh eyes and check three things: legibility at thumbnail size, spelling on any text, and whether the composition reads as intentional or accidental. About one in five designs fails this check and gets regenerated with a tweaked prompt. That rate hasn't dropped much over time, so I've stopped expecting it to.

## File Naming and Catalog Hygiene

The agent's sizing script names files by niche, date-stamp, and version: `outdoor-hiker-v3-4500x5400.png`. The date stamp is for my records only, not publication. The version number tracks which prompt variation won. This naming convention saved me when I had to find and replace a design across three storefronts after a color issue. Without it, I'd have been hunting through hundreds of identical-looking thumbnails.

## Where the Workflow Breaks Down

Color accuracy is my recurring headache. What looks like a warm rust on my monitor prints as a slightly muddy orange on cotton. I've stopped trusting on-screen previews entirely for color-critical designs and now order a single sample shirt before listing any design with a specific brand color. That sample costs me about $12 and takes a week to arrive. It's annoying, but cheaper than refunding a batch of customer orders.

The other weak point is niche research. The agent generates what I ask for, but it doesn't tell me whether anyone wants that design. I still do my own keyword and trend research before writing a brief, which takes about ten minutes per niche. I've tried asking the agent to suggest niches and the suggestions are generic, the kind of thing you'd find on any listicle.

## What I'd Do Differently Starting Today

If I were setting this up from scratch, I'd build the naming convention first, before generating a single image. I lost about six hours early on reorganizing a messy folder of files with no system. I'd also set the color-count rule from day one instead of discovering it after a bad print run.

The workflow isn't magic. It's a faster version of the same judgment calls I was already making by hand. The agent removes the tedious middle steps, not the thinking. That's the part worth keeping in mind.
