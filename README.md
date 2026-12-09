# Telegram Earning Bot

Ek hi Telegram bot ke andar multiple earning jobs 24/7 chalte hain. Aapko sirf **Yes / No** buttons tap karne hain — baaki saara kaam agents khud karte hain.

## Kaise kaam karta hai

```
Agent (24/7 chalta hai)
   -> kaam ka draft/proposal banata hai
   -> Telegram par message + [Yes] [No] buttons
   -> Yes  => agent turant execute karta hai (GitHub publish / webhook post)
   -> No   => proposal reject, agent next kaam pe chala jata hai
```

## Jobs (built-in)

| Job | Kya karta hai | Approval ke baad |
|---|---|---|
| `article` | AI se article likhta hai (Mistral API) | GitHub repo ke `articles/` folder me publish |
| `social` | Social post ka draft banata hai | Webhook (Zapier/Make/Buffer etc.) par post |
| `report` | Daily report bhejta hai (approval nahi chahiye) | Direct message |

Naye jobs add karne ke liye `agents/` me naya agent banao aur `jobs.yaml` me enable karo — bot khud usko parallel chalayega.

## Setup

1. **Telegram bot token lo**: Telegram me [@BotFather](https://t.me/BotFather) kholo -> `/newbot` -> token copy karo.
2. **GitHub token lo**: [github.com/settings/tokens](https://github.com/settings/tokens) -> fine-grained token banao with `Contents: Read and write` permission on this repo.
3. **Mistral API key** (optional, for AI articles): [console.mistral.ai](https://console.mistral.ai) se lo. Without it, template articles generate honge.
4. **Posting webhook** (optional, for social jobs): Zapier/Make/Buffer ka webhook URL.
5. Configure karo:

```bash
cp .env.example .env
# .env me tokens bharo
pip install -r requirements.txt
python main.py
```

6. Telegram me apne bot ko `/start` bhejo — chat register ho jayega aur agents turant kaam shuru kar denge.

## Jobs customize karna

`jobs.yaml` edit karo:

```yaml
article:
  enabled: true
  interval_seconds: 21600   # har 6 ghante me naya proposal
  topics:
    - "AI tools for passive income"
    - "Freelancing tips for beginners"
```

- `interval_seconds` kam karo = zyada proposals
- Topics apne hisaab se badlo = wahi earning content

## 24/7 chalana - ZERO manual work

### Option A: GitHub Actions pe (recommended, free, ToS-safe)
1. Is repo me ye secrets add karo (Settings -> Secrets and variables -> Actions -> New repository secret):
   - `TELEGRAM_BOT_TOKEN` - BotFather wala token
   - `GITHUB_TOKEN` - contents write permission wala token (Actions ka built-in GITHUB_TOKEN bhi kaam karta hai)
   - `MISTRAL_API_KEY` (optional) - AI articles ke liye
   - `POSTING_WEBHOOK_URL` (optional) - social posts ke liye
   - `CHAT_ID` (optional) - apna Telegram chat id, to /start bhi na karna pade
2. Bas. Har 30 min me ek chhota run hota hai (2-5 min):
   - pending approvals process karta hai (Telegram updates 24h tak store hote hain, to aap jab bhi Yes/No dabao, agle run me execute hoga)
   - naye proposals Telegram pe bhejta hai
   - apni state repo me commit kar deta hai (`state/state.json`)
3. Ye pattern ToS-safe hai - lambi 24/7 running jobs nahi, chhote scheduled runs. Aapka PC band bhi ho to koi fark nahi padta.

### Option B: VPS pe (instant approvals)
- Railway / Render / Hetzner VPS: start command `python main.py` (long-polling mode, approve karte hi turant execute)

## Sab kuch Telegram se control karo

| Command | Kaam |
|---|---|
| `/start` | Chat register karna |
| `/jobs` | Active jobs + schedule dekho |
| `/addtopic <text>` | Naya article topic add karo |
| `/setinterval <job> <seconds>` | Job ka schedule badlo |
| `/pending` | Queue me pade proposals |
| `/status` | Bot/repo status |

Files edit karne ki koi zaroorat nahi - sab bot ke andar se hota hai.


## Security

- `.env` ko kabhi commit mat karo (already gitignored)
- Telegram token aur GitHub token sirf environment me rakho
