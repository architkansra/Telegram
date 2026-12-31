# AI agents tee design

# AI Agents for T-Shirt Design: My Print-on-Demand Workflow

I used to sketch tee concepts in a notebook and hope one would catch. Now I run a small print-on-demand shop where most of my catalog moves through an AI agent pipeline before it ever hits a mockup. Here is how the system works, what it costs, and where it still needs me.

## The agent chain I use

I split the design process into five distinct agent roles. Each one handles a specific job, and I review the output before anything goes live.

**1. Research agent**  
I feed it seed keywords—things like "vintage camping," "accountant humor," or "black cat owner"—and it returns 20 to 30 micro-niches with phrase suggestions. It looks for wordplay, specific job titles, and hobby subcultures that have room for new designs.

**2. Concept agent**  
This agent takes a niche phrase and writes a design brief: layout style (centered chest, pocket print, all-over), color palette (max three ink colors for screen printing), typography direction, and a one-sentence visual description. A typical brief might read: "Distressed serif text arched over a minimalist tent icon, navy and cream only, no gradients."

**3. Image agent**  
I run the brief through an image generator. For text-heavy shirts I use Ideogram because it renders lettering more reliably. For icons and illustrations I use Midjourney. I generate four to six variations per brief and keep the ones with clean edges and transparent-friendly backgrounds.

**4. Layout agent**  
I drop the chosen graphic into Canva Pro and place it on a mockup template. I use a set of saved brand templates so the shirt color, fold shadows, and placement stay consistent across listings. Remove.bg handles background cleanup when I need a transparent PNG for the print provider.

**5. Listing agent**  
The final agent drafts the product title, tags, and description based on the original niche phrase. I paste the draft into the marketplace listing and adjust the tags to match the platform’s character limits.

## Concrete numbers from my shop

- I can produce 40 to 60 design variations in a single afternoon once the research agent has a niche list.
- I upload 8 to 12 new listings per week across my store.
- Image generation costs roughly $0.12 to $0.30 per finished design in API or subscription fees.
- My royalty per shirt lands between $4 and $7, depending on the base price and marketplace.
- My best-performing single design has sold over 300 units since it was listed.

## The honest limitation

The agents are excellent at volume and variation, but they are weak at brand consistency. Colors shift between generators, and text kerning often needs manual correction. I spend about 20 percent of my time hand-fixing layouts and checking color separation so the print does not look muddy on dark fabric. If you skip that review step, you will get refund requests and poor reviews.

## How I use it for Pinterest pins

I take the final mockup images, add a short text overlay in Canva pointing to the shirt niche, and schedule them as design pins. The pins link to the product listing, and because the mockup already shows the shirt on a model, the click-through rate stays higher than with flat graphics alone.

If you are building a print-on-demand catalog, treat AI agents as a production line, not a replacement for taste. The agents generate the options; you still choose which ones are worth printing.
