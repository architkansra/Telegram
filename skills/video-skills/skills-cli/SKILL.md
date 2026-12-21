---
name: skills-cli
description: Discover and run agent skills from the open skills.sh ecosystem using the vercel-labs skills CLI. Use when an obstacle needs a reusable skill candidate.
source: https://github.com/vercel-labs/skills
---

# Skills CLI

## Capabilities
- Search skills.sh with `npx skills find <query>`.
- Inspect candidates before installation.
- Install with `npx skills add <owner/repo@skill>` only after review.
- Run one skill without installation with `npx skills use <source>@<skill>` after approval.

## Bot rules
- Discovery is read-only and must not install or execute anything automatically.
- Owner approval is required before `add` or `use`; the bot command is `/installskill <owner/repo@skill>`.
- Review the skill source, instructions, and permissions before approval.
- If installation, loading, or the resulting workflow fails, uninstall the skill immediately.
- Never use a discovered skill to bypass access controls, anti-bot protections, or platform rules.
