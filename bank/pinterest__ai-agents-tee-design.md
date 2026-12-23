# AI agents tee design

# How I Use AI Agents to Design T-Shirts That Actually Sell

I've been running a print-on-demand tee shop for about three years. For the first eighteen months, I designed everything by hand in Illustrator. Then I started testing AI agents to handle the repetitive parts of the workflow. Here's what actually works and what doesn't.

## The Setup I Actually Use

My current stack is simple. I use a single AI agent (I built mine on top of a fine-tuned vision-language model, but you could use any agent framework that supports image generation and file output) to handle three jobs: trend research, mockup generation, and listing copy. I keep the design decision itself human.

The agent runs on a cron job every morning. It pulls from three sources: Etsy bestseller tags in my niche, Google Trends data for my keyword list, and my own shop's conversion data. It outputs a ranked list of ten concepts with estimated demand scores. I review that list over coffee and pick two or three to pursue.

## From Concept to Print-Ready File

Once I pick a concept, I brief the agent with a structured prompt that includes:

- Target audience (age range, interests, aesthetic preference)
- Color palette constraints (max four colors for screen printing cost control)
- Text requirements (exact wording if any, font style preference)
- Print area (chest pocket, full front, back only)

The agent generates four variations. I pick one, then run it through a separate upscaling step. I use a 4x upscaler to get files above 4500 pixels on the longest edge. Anything below 3600 pixels gets rejected. Print-on-demand providers will accept lower, but I've had issues with fuzzy prints at 300 DPI below that threshold.

Then comes the manual part I won't skip: I open the file in Photoshop and check it at 100% zoom. I look for text artifacts, weird fingers on any character illustrations, and color banding. About one in three AI-generated designs has a text error. Every single time. I fix those manually with the clone tool and text replacement.

## The Mockup Step That Changed My Conversion Rate

Before I used AI agents, I was spending forty minutes per design on mockups. Now the agent generates twelve mockup variations using my template library in about ninety seconds. I have six base templates (three flat-lay, three on-model) and the agent swaps in the design, adjusts perspective, and outputs PNG files.

The one template that outperforms everything else: a simple black tee on a white background with the design centered. That single mockup drives roughly sixty percent of my click-throughs. I stopped making elaborate lifestyle mockups after testing showed they performed worse for my audience.

## Listing Copy That Doesn't Sound Robotic

I have the agent draft titles and descriptions, but I edit every word. The agent tends to stuff keywords aggressively. I cut titles down to under sixty characters and descriptions to under two hundred words. I include three specific details in every listing: fabric weight (I use 180 GSM cotton), print method (DTG), and care instructions. Those three details reduced my return rate from six percent to under two percent.

## What I Learned About Pricing

I tested three price points: nineteen dollars, twenty-four dollars, and twenty-nine dollars. At nineteen, margins were too thin after provider fees. At twenty-nine, conversion dropped by forty percent. Twenty-four dollars is my sweet spot for standard tees. For designs with back printing, I charge twenty-seven.

## The Honest Limitation

Here's the trade-off I haven't solved: AI agents are excellent at generating visual volume but poor at brand consistency. If you want a cohesive shop identity where every design feels like it belongs together, you'll spend significant time editing outputs to match your established style. My shop has a specific illustration style I've refined over two years, and the agent drifts from it about half the time. I've considered training a custom model, but the cost and time investment hasn't justified the return yet.

The other issue: niche saturation. When multiple sellers use similar AI tools, designs converge. I've seen my own concept appear on three other shops within a month. The agent can't protect originality. My workaround is to always add one hand-drawn element or custom text treatment to every design. That single human touch makes the design uncopyable and gives me a defensible style.

## My Weekly Numbers

I produce twelve designs per week. About eight make it to live listings. Four of those eight sell at least one unit in the first month. Two of those four become consistent sellers. I run about sixty active listings at any time and retire designs that haven't sold after ninety days.

The math works at this volume because my marginal cost per design is roughly forty cents in API calls plus my time. When I was designing manually, I was producing three designs per week. The agent didn't make me a better designer. It made me faster at the parts that weren't creative anyway.
