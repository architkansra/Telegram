# AI tools for passive income

# How I Use AI Tools to Run a Small Digital Product Line

I sell digital templates and short audio loops through a checkout page. Most of the production work is handled by a small stack of AI tools. I do not employ anyone, and I do not run ads. The system runs on a schedule I set once.

## The products

I maintain two product types:

1. Notion templates for freelancers who need to track clients and invoices.
2. Thirty-second ambient audio loops for video creators.

Each product lives on Gumroad. When someone buys, Gumroad delivers the file and Stripe handles the payout. I only intervene when I add a new product or when a customer asks a question.

## The tool stack

- **Claude** — writes sales page copy and the three-email welcome sequence that goes out after purchase.
- **Notion AI** — cleans up template instructions and translates placeholder data into realistic examples.
- **Midjourney** — generates cover art and thumbnail images for product listings.
- **Canva** — resizes Midjourney outputs into Gumroad-ready banners.
- **ElevenLabs** — produces spoken-word versions of written guides when I want to offer an audio upsell.
- **Gumroad** — hosts files, collects payment, and delivers download links.
- **Stripe** — processes the actual card transactions.
- **Zapier** — sends new buyer emails to MailerLite and triggers the welcome sequence.
- **MailerLite** — stores the email list and sends the automated sequence.

## The workflow

**Step 1: Outline the product in Notion.**  
I write what the template does, who it is for, and what problem it solves. I keep this under one page.

**Step 2: Draft copy with Claude.**  
I paste the outline into Claude and ask for a sales page headline, four bullet points, and a short FAQ. I also ask for a welcome email sequence: one email immediately after purchase, one two days later, and one five days later. I edit the output so it sounds like me, not a robot.

**Step 3: Build the asset.**  
For Notion templates, I build the actual workspace, add dummy data, and use Notion AI to rewrite generic instructions into step-by-step guidance. For audio loops, I generate the track, master it to -14 LUFS, and export as MP3.

**Step 4: Make the cover image.**  
I run a Midjourney prompt describing a clean, flat-lay workspace or an abstract sound wave, depending on the product. I take the best result into Canva, add the product title in a readable font, and export at 1200 by 630 pixels.

**Step 5: List on Gumroad.**  
I upload the file, write the description using the Claude draft, set the price, and connect my Stripe account. Templates sell for $19. Audio packs sell for $12.

**Step 6: Automate the follow-up.**  
I use Zapier to watch for new Gumroad sales. When a sale happens, Zapier adds the buyer to a MailerLite audience and starts the three-email sequence. The first email delivers the download again and includes a short getting-started video. The second asks for feedback. The third offers a discount on the next product.

## What the numbers look like

Building one new product takes me about six hours, mostly spent editing AI output and testing the purchase flow. Once it is listed, maintenance is near zero. My monthly revenue from this line ranges between $400 and $900, depending on how many products are live and whether any go viral on Pinterest or Twitter. I treat the extra income as a buffer, not a salary.

## The honest limitation
