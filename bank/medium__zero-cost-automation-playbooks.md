# Zero-cost automation playbooks

# The Zero-Dollar Automation Stack I Use to Run a One-Person Online Business

I started my first automated income stream with a $0 budget and a laptop that overheated if I opened more than three browser tabs. I had no ad spend, no developer, and no existing audience. What I had was time and a willingness to connect free tools with duct tape and logic.

That constraint became the playbook. If you cannot pay for software, you pay with precision. Here is the exact system I built and still use, broken into three repeatable playbooks.

## Playbook 1: The Free Lead Capture and Nurture Loop

**Goal:** Collect email addresses and send a welcome sequence without paying for a landing page builder or email marketing platform.

**Tools:** Carrd (free tier), Google Sheets, MailerLite (free tier up to 1,000 subscribers), Make.com (free tier)

**The flow:**
1. Build a single-page site on Carrd with one email input field and a button.
2. Connect the form to a Google Sheet using Make.com. Every submission creates a new row with a timestamp and email address.
3. Use Make to watch that sheet. When a new row appears, add the email to a MailerLite audience and trigger a five-email welcome sequence spaced two days apart.
4. The final email in the sequence links to a low-cost digital offer or a Calendly booking link.

**Concrete numbers:** I run this on roughly 100 new subscribers per month. The entire stack costs $0 until I cross the free-tier limits. Setup took one afternoon. Maintenance is under ten minutes per week.

## Playbook 2: The Content Queue That Posts Itself

**Goal:** Publish content across social platforms daily without logging in every morning.

**Tools:** Google Sheets, Make.com, Gumroad (for the offer link), Twitter and LinkedIn free APIs

**The flow:**
1. Create a Google Sheet with columns: Date, Platform, Status, Copy, Link.
2. Write ten posts in one sitting. Set Status to "Draft."
3. Build a Make scenario that runs once per day. It looks for rows where Status is "Ready" and the date matches today.
4. When it finds a match, it posts the copy and link to the selected platform and updates the Status to "Posted."
5. If the post fails, Make sends me a Telegram message so I can fix it manually.

**Concrete numbers:** I queue ten posts on Monday. The automation handles distribution for the next ten days. I spend fifteen minutes reviewing the Telegram alerts, and the rest of the week runs without me touching the apps.

## Playbook 3: Digital Product Delivery Without a Storefront

**Goal:** Sell a PDF, template, or guide and deliver it automatically without building a checkout page.

**Tools:** Gumroad (free to start, percentage taken only on sales), Make.com, Gmail

**The flow:**
1. Upload the digital file to Gumroad as a product. Set the price to whatever you want, including $0 if you are using it as a lead magnet.
2. Connect Gumroad to Make using the webhook trigger. When a purchase completes, Make receives the buyer’s email and product ID.
3. Make sends the file from Google Drive or Gumroad’s delivery link via Gmail.
4. Make also adds the buyer to a separate MailerLite list labeled "Customers" so they do not receive the general welcome sequence.

**Concrete numbers:** I have delivered over 200 digital units through this flow. The only cost is Gumroad’s transaction fee when money actually changes hands. If no one buys, the system costs nothing.

## The Honest Limitation

Free tiers have ceilings. Make.com limits operations per month. MailerLite caps subscribers. Gumroad takes a cut of every sale.
