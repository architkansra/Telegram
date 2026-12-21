---
name: reverse-api-engineer
description: Discover typed clients for public read-only endpoints used by clipping source pages. Use for public API discovery only, never for logged-in automation or access-control bypass.
source: https://github.com/kalil0321/reverse-api-engineer
---

# Reverse API Engineer

## Capabilities
- Capture public network traffic and generate typed API clients in Python, JavaScript, TypeScript, Go, Java, and other supported languages.
- Support agent, manual, and engineer workflows with scriptable JSON output.
- Turn public page endpoints into reusable read-only clients.

## Bot rules
- Use only for public GET/read endpoints needed for clipping source discovery.
- Prefer existing direct HTTP, RSS, and official API paths before generating a client.
- Never capture cookies, authorization headers, sign-in sessions, or perform writes.
- Do not use generated clients to bypass access controls, rate limits, or bot protections.
