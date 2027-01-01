# Passive income systems

# The Passive Income Systems That Actually Paid My Rent (And the Ones That Didn't)

I've built seven income streams over the past decade. Three failed completely. Two barely cover their hosting costs. Two pay my mortgage.

Here's the breakdown of what worked, what didn't, and the specific mechanics behind each.

## The Two That Pay the Bills

### 1. Micro-SaaS: PDF Tool for Real Estate Agents ($3,400/month)

Built in 2019 on a weekend using Laravel and a $40 Tailwind UI kit. Solves one problem: converting messy MLS data exports into client-ready PDF comparison sheets.

**The stack:** Laravel Forge + DigitalOcean ($24/month), SendGrid for transactional email ($15/month), Stripe for billing. Zero employees.

**Acquisition:** Cold emailed 200 agents. 12 replied. 3 bought. Those 3 referred 40 more in year one. Now 140 paying users at $29/month. Churn sits at 3.2% annually—agents don't switch tools once their workflow locks in.

**Maintenance:** 2-3 hours/month. Mostly dependency updates and occasional Stripe webhook debugging. I automate security patches via GitHub Dependabot.

**The trade-off:** It's a niche tool in a dying industry. MLS platforms are slowly building this natively. I give it 3-4 more years before revenue drops 50%. No moat beyond switching costs.

### 2. Digital Product: Notion Template System for Freelancers ($1,800/month)

Launched 2021. A $47 template pack: project tracker, invoice generator, client portal, tax estimator. Built in Notion, sold via Gumroad.

**Numbers:** 3,200 units sold lifetime. 60% organic search (long-tail: "freelance notion template tax tracker"), 25% Twitter thread compounding, 15% affiliates (10 creators at 30% commission).

**Maintenance:** Near zero. Updated the tax brackets once in 2023. Answer 2-3 support emails/week—mostly "how do I duplicate this?"

**The limitation:** Notion could change their sharing model tomorrow and break the delivery mechanism. I have zero control over the platform. Also, template market is saturated—conversion rate dropped from 4.2% to 1.8% over two years.

---

## The Two That Barely Cover Hosting

### 3. Affiliate Site: "Best Tools for X" ($180/month)

50 articles targeting "best [category] software" keywords. Built on WordPress + GeneratePress. Content cost: $3,200 for 50 articles via vetted Upwork writers ($65/article).

**Traffic:** 12,000 sessions/month. 85% organic. Revenue: Amazon Associates ($40), SaaS affiliate programs ($140).

**Why it stalls:** Google's product review updates killed 60% of traffic in 2022. Recovery requires rewriting every article with original testing data—photos, screenshots, video. I won't do it. The ROI math doesn't work: $150/article rewrite × 50 = $7,500 for uncertain recovery.

**Lesson:** Affiliate content without original testing is a depreciating asset. I treat this as a $180/month annuity that will eventually hit zero.

### 4. Print-on-Demand: Technical T-Shirts ($95/month)

~200 designs uploaded to Redbubble and TeePublic since 2020. Niche: dev humor, sysadmin jokes, Kubernetes puns.

**Reality:** 90% of revenue comes from 12 designs. The other 188 earn pennies. I stop uploading. Margins too thin ($3-5/shirt) and platform algorithm changes randomly suppress visibility.

**Honest assessment:** This is a hobby that pays for coffee. Not a system.

---

## The Three That Failed

### 5. Dropshipping: Home Office Accessories (Lost $4,200)

Shopify store, Oberlo suppliers, Facebook ads. 2018.

**What killed it:** Ad costs doubled in 60 days. Supplier shipped wrong color on 30% of orders. Chargebacks hit 2.8%—Stripe held $3,000 reserve. I quit at month 4.

**Takeaway:** No control over fulfillment, no brand moat, platform dependency on FB ads. Pure arbitrage dies when margins compress.

### 6. Course: "Build a Micro-SaaS in 30 Days" (Lost $1,800 production cost)

Recorded 6 hours of video. Launched to 2,000 email subscribers. 47 sales at $97. Refund rate: 14%.

**Why:** Buyers wanted hand-holding, not videos. I refused to build a cohort component. Competitors shipped cohort-based versions at $500+ and ate the market.

**Lesson:** Information products require community or accountability to justify price. Pure content courses race to zero.

### 7. Mobile App: Habit Tracker for Developers (Lost 400 hours, $0 revenue)

React Native. App Store + Play Store. 200 downloads. 3 daily active users after month 2.

**Failure mode:** No distribution channel. ASO doesn't work for utility apps without brand. Paid acquisition CAC > LTV. I had no audience in this niche.

**Hard truth:** Building the product is 20% of the work. Distribution is 80%. I keep relearning this.

---

## The Meta-System: How I Evaluate New Ideas Now

Every new project passes through this filter before I write code or spend money:

| Criteria | Threshold | Why |
|----------|-----------|-----|
| **Recurring revenue potential** | Yes/No | One-time sales require constant acquisition |
| **Platform dependency** | < 2 critical platforms | Notion + Gumroad = 2. Shopify + FB + Supplier = 3 (too many) |
| **Distribution channel I own** | Email list or SEO asset | Rented audiences vanish |
| **Maintenance ceiling** | < 5 hrs/month at scale | Otherwise it's a job |
| **Moat** | Switching cost or data advantage | Templates have none. SaaS has workflow lock-in. |
| **Downside cap** | < $500 + 40 hours to test | Limits catastrophic failure |

If it fails any criterion, I don't build it.

---

## What I'd Build If Starting Today

**A B2B data product.**
