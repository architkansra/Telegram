# ANTI-BLOCKING POLICY — YouTube transcript + web scraping pipeline (R223, user-approved)

## GOLDEN RULE
1 request = 1 video, gap 60s+ between requests to the same service. Burst = flag = RequestBlocked.

## YOUTUBE TRANSCRIPT RULES
1. **Ek-ek karke** — kabhi 2+ videos parallel/back-to-back nahi (burst ne 4/4 videos block karwaye the, control-test se proof).
2. **Cooldown ladder** on RequestBlocked: 60s → 5 min → 30 min. Instant-retry KABHI nahi (dosh badhta hai).
3. **Control-test pehle**: agar error pattern naya hai, pehle 1 famous public video se tool check — IP problem ya video problem, pehle hi pata chalega.
4. **Cache zaroori**: transcript ek baar mila = local file me save. Same video dobara fetch NAHI.
5. **Captions-band video pe 1 hi try** — TranscriptsDisabled permanent hota hai, retry bekaar.
6. Sirf **public videos** — private/age-restricted pe force nahi (policy + bekaar).
7. Timing: UTC raat (India subah) pe YouTube ke blocks thode dheele — heavy batches wahi.

## OBSCURA (stealth browser) RULES
8. **CF site = 1 attempt per hour** — interstitial loop me 3+ baar mat atko, IP aur kharab hota hai.
9. `--storage-dir` hamesha — cookies persist, challenge dobara na ho.
10. `--eval` + `--wait N` JS-apps ke liye; shell-page mila to samjho IP-limited hai — aage mat maro.
11. Same domain pe obscura+httpx dono se hammering KABHI nahi — ek hi rasta, ek hi time pe.

## MIRRORS (invidious/piped) RULES
12. Ek kaam ke liye max 2 instances try — poora instance-list scan nahi (log bhi dekh lete hain).
13. Mirror se mila data = same cache rule.

## LOGGING + HONESTY
14. Har block errorbox me — type + endpoint + timestamp (pattern track hota rahega).
15. Report me hamesha "pending verify" agar block hua — jhooth nahi.
16. ToS-safe hi: koi DRM bypass nahi, koi login-cookie use nahi, koi paid-service reverse nahi — humara anti-violation policy sabse upar.

## ESCALATION (agar phir bhi block ho)
17. IP change possible nahi (GitHub Actions fixed IPs) → to delay hi hathiyar hai: ghanton ka gap, agli cycle me try.
18. Alternative source pe shift (search-site ka apna API, official docs) — ek hi darwaze pe na pit jao.

## RULE 19 (R230) — SUBS-MODE FIRST
- youtube-transcript-api ab aksar RequestBlocked hai (YouTube tightened).
- PEHLE yt-dlp subtitles mode try karo (R227/R229 proven):
  `yt-dlp --js-runtimes node --remote-components ejs:github --write-auto-subs --write-subs --sub-langs 'en.*' --skip-download -o NAME URL`
- 12s pacing me 8/10 videos mile, zero blocks. API package sirf fallback.
- VTT → plain text dedupe karke cache karo (usi policy rules ke saath).
