# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I sell about 40 shirts a month through print-on-demand, and roughly 70% of my bestsellers started as AI agent experiments. Not the "type a prompt and hope" kind — I'm talking about agents that run a repeatable workflow: research, generate, refine, mockup, and list.

Here's the exact pipeline I've settled on after burning through a lot of wasted credits.

## The agent stack

I use three agents in sequence, not one. Each does one job.

1. **Research agent** — scrapes trending search terms from marketplace autocomplete (not social feeds). I feed it a niche seed like "retro camping" and it returns 25–40 long-tail phrases ranked by competition. I keep the ones with low seller count.
2. **Design agent** — takes the top 5 phrases and generates 4 variations each. I run at 1024×1024 with a transparent background. Flat graphics, not photorealistic scenes — text plus simple iconography prints cleaner.
3. **Listing agent** — writes the title, 5 tags, and a description per design, then uploads mockups to the storefront.

## The numbers that matter

- Generation cost per design: ~$0.04
- Time from seed phrase to listed product: 11 minutes
- Hit rate (sells at least once in 30 days): about 1 in 6
- Best month so far: 58 units, mostly one retro hiking design

I keep a kill rule: if a design gets zero sales in 21 days, I archive it. That discipline is what keeps the catalog from ballooning into noise.

## My refinement loop

Raw generations are rarely print-ready. I run every keeper through a 3-step cleanup:

- Upscale to 4500×5400 (DTG print spec)
- Remove stray artifacts with a quick manual brush pass
- Test on a dark and a light mockup — if the design disappears on one, I adjust contrast

The manual brush pass is the part I won't automate. It's 90 seconds per design and catches the weird edge cases agents miss, like floating dots and broken letterforms.

## One honest limitation

Color accuracy. Agents are bad at predicting how a design reads on physical fabric. My on-screen teal printed as murky green twice before I started ordering a single sample print before scaling any design. That's $12 and 4 days of buffer, and it has saved me from running ads on duds more than once.

## The takeaway

The leverage isn't the generation — it's the research and listing automation. Anyone can make a graphic. The edge is knowing which phrase to design for, then getting it in front of buyers before the niche saturates. Keep the human in the cleanup and sampling steps, and let the agents handle the volume.
