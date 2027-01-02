# AI tools for passive income

# Building an Automated Micro-Asset with LLM APIs: A Developer's Architecture

The phrase "passive income" usually brings to mind low-effort affiliate spam or recycled templates. For software engineers, however, automation is simply a systems engineering problem: you identify an information asymmetry, write an ingestion pipeline, transform the data using machine learning models, and deliver it through an automated distribution channel.

I run a small technical intelligence service that aggregates niche developer telemetry, summarizes changelogs across open-source repositories, and packages the results into a weekly digest with a paid archive. Once deployed, the system runs with zero manual intervention on a standard cron schedule, yielding roughly $620 per month against $18 in operational costs.

Here is the exact architecture, the tools involved, and the engineering trade-offs required to build an automated software asset that actually runs itself.

---

## The System Architecture

The core philosophy is simplicity: use serverless primitives, static outputs, and stateless model calls to keep maintenance costs near zero.

```
[Cron Trigger]
      │
      ▼
[Ingestion Engine] (Node.js script on GitHub Actions)
      │
      ▼
[LLM Parser] (Structured JSON extraction via API)
      │
      ▼
[Database / Storage] (Supabase PostgreSQL)
      │
      ├──► [Static Build] (Astro on Cloudflare Pages)
      └──► [Email Dispatch] (Transactional API via Resend)
```

### 1. Data Ingestion Layer

The workflow triggers via a schedule block in GitHub Actions twice a week. Instead of running a long-running VPS, GitHub Actions provides free runtime for small public/private tasks, keeping compute overhead at $0.

The ingestion script pulls raw text from RSS feeds, release notes, and commit logs across a predefined list of thirty repositories:

```typescript
// fetchChangelogs.ts
interface RawChangelog {
  repo: string;
  rawText: string;
}

export async function fetchUpstreamReleases(repos: string[]): Promise<RawChangelog[]> {
  const results: RawChangelog[] = [];
  
  for (const repo of repos) {
    const res = await fetch(`https://api.github.com/repos/${repo}/releases?per_page=3`, {
      headers: {
        'Authorization': `Bearer ${process.env.GITHUB_TOKEN}`,
        'User-Agent': 'ChangelogDigest-Collector'
      }
    });
    
    if (!res.ok) continue;
    const data = await res.json();
    
    for (const release of data) {
      results.push({
        repo,
        rawText: release.body || ""
      });
    }
  }
  return results;
}
```

### 2. Structured Extraction via LLM APIs

Raw
