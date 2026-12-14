# ANTI-VIOLATION POLICY — Prospector Engine (R220 study-based)

Ye file hi engine ka kaanon-kanooni (legal/ToS) rulebook hai. Prospector.py aur
koi bhi future outreach feature isko follow karega. Koi bhi limit yahan badli
jaaye to code bhi update hoga — dono ek saath.

## 1. GitHub Actions (hosting platform)

- **Hard floor: 5 minute cron** — GitHub ka official minimum. Is se chhota
  (`* * * * *`, `*/2`) silently skip hota hai — likha hi mat karo.
- **Violation line = keep-alive / serverless hosting / continuous compute.**
  Safe pattern = CHHOTE scheduled batches with gaps.
- Humara choice: **cron har 10 min** (3,13,23,33,43,53 — top-of-hour load se
  door, fill engine ke 5/20/35/50 slots se no-collision), run cap 10 min,
  budget cap 12 brain calls. Worst duty-cycle ~50% = scheduled batch, NOT
  hosting. 5-min cron possible tha par load me skip + quota waste — 10 min
  optimal hai.
- Public repo = free unlimited minutes. Schedule 60 din inactivity pe disable
  hota hai (public repo) — humara bot roz commits karta hai, safe.
- Watchdog apni maut report karta hai: har run event likhta hai, 30+ min se
  koi prospect run nahi hua to watchdog error uchhalega.

## 2. Email outreach (PHASE-2 — abhi OFF, tabhi on hoga jab mailbox hoga)

- **Hard ceiling: 50 cold emails/day/inbox. Never more.**
- **Warmup ramp (2026 standard):** week-1 5-10/day (warmup traffic only) →
  week-2 10-20 → week-3 20-30 → week-4 25-40. Increment +3-5/day.
- **Ramp jump rule: kabhi 1.5-2x se bada jump nahi, aur do jumps ke beech
  kam se kam 3 din.**
- **Spam complaint rate 0.10% se upar = turant volume aadha karo. 0.30% =
  domain mar gaya.**
- **Compulsory har email me:** working opt-out line + physical postal address
  (CAN-SPAM) + saccha From/Subject. DMARC + SPF + DKIM set kiye bina volume
  send karna MANA hai (Gmail/Yahoo 5.7.x permanent reject karte hain).
- **Business hours of prospect's timezone** me hi bhejo. Weekend sends = spam
  signal.
- **Kabhi purchased/scraped-in-bulk list use nahi.** Sirf hamara prospect
  pipeline (public sources, verified format) + manual adds.
- Sending domain primary business domain nahi hoga — dedicated domain.

## 3. Data sourcing (abhi, phase-1)

- Sirf PUBLIC sources: open web search results, public homepages, public
  profiles. Login-ke-piche ka data (LinkedIn auth-walls, paid DBs) kabhi nahi.
- Homepage se sirf mailto: links public contact emails — koi guess/brute-force
  email pattern generation nahi (bounces = domain damage).
- Prospect ke data ka use sirf outreach context me. Respect opt-outs — ek baar
  opt-out aaya to state me `do_not_contact` flag, hamesha ke liye skip.

## 4. Honesty rule (Harvey se uthaya)

- Prospect pooche "tum AI ho?" to saccha jawab: haan.
- Koi fake scarcity, fake case-study, fake numbers nahi.
