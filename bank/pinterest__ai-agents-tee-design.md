# AI agents tee design

# AI Agent Tee Design: My Automated Print-on-Demand Workflow

I run my tee shop through a chain of AI agents instead of a design team. Here is the exact setup I use to go from idea to listed product without touching a pencil.

**Step 1: Prompt the concept agent**  
I start with a text agent that generates 50 niche-specific design concepts in one batch. I feed it parameters like "minimalist line art," "vintage distressed typography," or "dark academia botanical," plus target audience constraints. The output is a spreadsheet of titles, descriptions, and visual prompts.

**Step 2: Generate the artwork**  
I pipe those prompts into an image agent set to 4500 x 5400 pixels at 300 DPI, which is the standard for print-on-demand fulfillment. I run five variations per concept, then select the three with clean negative space and centered composition. I upscale the winners and run them through a background remover so they export as transparent PNGs.

**Step 3: Build the mockups**  
An image agent places the designs on unisex cotton tees, oversized tees, and tote bags using lighting and shadow maps that match real fabric folds. I batch-render 20 mockups per design and keep the four that look sharpest at thumbnail size.

**Step 4: List and route orders**  
I connect the design files and mockups to my storefront through an automation layer. When a customer buys, the order routes to the print provider, the agent sends the correct file, and the tracking number posts back to the shop. I set my retail price between $24 and $28, which leaves roughly 20 to 30 percent margin after production and platform fees.

**Step 5: Monitor and prune**  
Once a week I check which designs have zero sales after 30 days and archive them. I keep the top 20 percent of performers and use their styles as the prompt template for the next batch.

**One honest limitation:** The image agent sometimes misses text inside a design, dropping letters or garbling short phrases. I always zoom in to 100 percent before approving a file, which adds about ten minutes of manual review per design. If you skip that step, you will eventually ship tees with misspelled words.

Start with one niche, run 20 designs, and let the data tell you which visual style your buyers actually want.
