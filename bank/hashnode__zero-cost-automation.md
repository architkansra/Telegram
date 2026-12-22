# Zero-cost automation

# Zero-Cost Automation: Running Production Workflows Without a Monthly Bill

I've been running automated workflows for side projects and client work for years without paying for CI/CD, scheduling, or hosting. The trick isn't finding one magical free platform—it's stitching together several free tiers that each do one thing well. Here's the actual stack I use, the specific limits I hit, and the one trade-off I accept.

## The Stack That Costs $0/Month

| Layer | Tool | Free Tier Limit | What I Use It For |
|-------|------|-----------------|-------------------|
| Compute | Oracle Cloud Always Free | 4 ARM cores, 24 GB RAM, 200 GB block storage | Always-on VM for cron, n8n, Uptime Kuma |
| CI/CD | GitHub Actions | 2,000 minutes/month (private repos) | Build, test, deploy on push |
| Hosting | Cloudflare Pages | Unlimited sites, 500 builds/month | Static sites, edge functions |
| Database | Supabase | 500 MB Postgres, 1 GB file storage | App data, auth, realtime |
| Monitoring | Uptime Kuma (self-hosted) | Unlimited checks on your VM | HTTP/TCP/keyword checks, status page |
| Workflow | n8n (self-hosted) | Unlimited on your VM | Webhook handlers, ETL, notifications |
| DNS/Edge | Cloudflare | Unlimited zones, workers (100k/day) | DNS, WAF, cache, Workers |

All of these have stayed free for years. Oracle's "Always Free" tier is the only one that requires a credit card at signup (for verification), but it never bills.

## A Real Pipeline: Content → Build → Deploy → Monitor

Here's a concrete workflow I run for a documentation site. Every piece is version-controlled and reproducible.

### 1. Repository Structure

```
docs-site/
├── .github/workflows/deploy.yml
├── package.json
├── src/
│   ├── content/          # Markdown files
│   ├── components/       # Astro components
│   └── pages/            # Routes
├── scripts/
│   └── validate-links.mjs
└── n8n-workflows/
    └── webhook-handler.json
```

### 2. GitHub Actions: Build + Deploy (`.github/workflows/deploy.yml`)

```yaml
name: Deploy to Cloudflare Pages

on:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read
  deployments: write

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      
      - name: Setup Node
        uses: actions/setup-node@v4
        with:
          node-version: '20'
          cache: 'npm'
      
      - name: Install dependencies
        run: npm ci
      
      - name: Validate internal links
        run: node scripts/validate-links.mjs
      
      - name: Build
        run: npm run build
        env:
          SUPABASE_URL: ${{ secrets.SUPABASE_URL }}
          SUPABASE_ANON_KEY: ${{ secrets.SUPABASE_ANON_KEY }}
      
      - name: Deploy to Cloudflare Pages
        uses: cloudflare/pages-action@v1
        with:
          apiToken: ${{ secrets.CLOUDFLARE_API_TOKEN }}
          accountId: ${{ secrets.CLOUDFLARE_ACCOUNT_ID }}
          projectName: docs-site
          directory: dist
          branch: main
```

**Minutes used per deploy**: ~2-3 minutes. At 2,000 minutes/month, that's ~800 deploys—plenty for a documentation site.

### 3. The Link Validator (`scripts/validate-links.mjs`)

This catches broken internal links before they deploy. It's 40 lines, no dependencies:

```javascript
import { readFileSync } from 'fs';
import { globSync } from 'glob';
import { resolve } from 'path';

const files = globSync('dist/**/*.html');
const allIds = new Set();
const errors = [];

// Collect all IDs
for (const file of files) {
  const html = readFileSync(file, 'utf-8');
  const matches = html.matchAll(/id="([^"]+)"/g);
  for (const match of matches) {
    allIds.add(match[1]);
  }
}

// Check anchor links
for (const file of files) {
  const html = readFileSync(file, 'utf-8');
  const matches = html.matchAll(/href="#([^"]+)"/g);
  for (const match of matches) {
    if (!allIds.has(match[1])) {
      errors.push(`${file} -> #${match[1]} (missing)`);
    }
  }
}

if (errors.length) {
  console.error('Broken internal links:\n', errors.join('\n'));
  process.exit(1);
}
console.log('All internal links valid');
```

### 4. Oracle Cloud VM Setup (One-Time, ~20 Minutes)

```bash
# 1. Create instance: VM.Standard.A1.Flex, 4 OCPU, 24 GB RAM, Ubuntu 22.04
# 2. SSH in, then:

# Docker + Compose
curl -fsSL https://get.docker.com | sh
sudo usermod -aG docker $USER
newgrp docker

# Directory for persistent data
mkdir -p ~/services/{n8n,uptime-kuma,postgres}

# docker-compose.yml
cat > ~/services/docker-compose.yml << 'EOF'
version: '3.8'

services:
  n8n:
    image: n8nio/n8n:latest
    restart
