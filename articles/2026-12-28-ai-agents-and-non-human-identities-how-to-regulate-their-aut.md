# AI Agents Are Becoming Employees. Now We Have to Decide Who Supervises Them.

A chatbot that drafts an email is a tool. An agent that can read your inbox, file a ticket, trigger a payment, and quietly retry when it fails is something else entirely. It is closer to a junior colleague than to software—and that distinction is where the real risk lives.

For telecoms and large enterprises, this shift is no longer abstract. Telefónica has been vocal about the cybersecurity implications of AI agents and non-human identities, and the conversation has moved from "should we use AI?" to "how do we govern identities that don't sleep, don't complain, and can act thousands of times per second?"

The uncomfortable truth: we built the identity layer for humans, then bolted automation onto it. Agents inherited long-lived credentials, broad permissions, and almost no accountability. That arrangement worked when bots were simple. It does not work now.

## What a Non-Human Identity Actually Is

Most people picture a hacker in a hoodie when they hear "cybersecurity." Most breaches don't look like that. They look like a perfectly valid credential doing something slightly wrong, forever.

A non-human identity (NHI) is any credential or account used by software rather than a person: service accounts, API keys, OAuth tokens, workload identities, and now the agents themselves. The difference between an old-fashioned service account and an AI agent is not just scale. It is intent. A service account does what it was wired to do. An agent decides what to do next based on context, and that decision can drift.

The useful mental model is not "software with a password." It is "a worker with a badge, a set of keys, and a job description that keeps rewriting itself."

## The Threat Is Already Here, Not Theoretical

Two recent stories make this concrete.

First, AI-powered attacks hit more than 50 Chinese payment firms, according to Caixin reporting. The detail that matters is not the geography. It is that attackers used AI to scale reconnaissance, craft credible phishing, and move laterally faster than defenders could respond. The defender's advantage—human speed—is eroding.

Second, an Anthropic engineer confirmed placing a trojan in Claude Desktop. Whatever the internal context, the lesson for enterprises is blunt: even trusted AI tooling can become a delivery mechanism. If your agent downloads, executes, or trusts external components without verification, you have handed an attacker a first-class identity.

And then there is the quieter risk: autonomy applied to high-stakes decisions. Indian courts carry more than 50 million pending cases, and projects like Adalat AI and Nyaay AI are exploring how AI can help. Whether you celebrate or worry about that, it illustrates the stakes. When an agent's output affects a person's liberty, employment, or money, "it usually works" is not a compliance strategy.

## How to Regulate Autonomy Without Killing It

The instinct in large organizations is to either ban agents outright or to let teams experiment in the shadows. Both fail. Bans push usage into personal accounts. Shadow IT removes visibility. The middle path is regulation that is legible to engineers and enforceable by security teams.

A few principles that hold up in practice:

**Tier autonomy by reversibility.** An agent that summarizes a document can run free. An agent that sends money, changes a firewall rule, or contacts a customer needs a human in the loop. Classify actions by how hard they are to undo, not by how impressive the demo looks.

**Give agents narrow identities, not inherited ones.** The common mistake is assigning an agent a developer's or a service account's credentials "temporarily." Temporary becomes permanent. Issue short-lived, scoped tokens tied to a specific task, with explicit expiry. If the token cannot do the dangerous thing, the agent cannot do the dangerous thing, no matter how clever it gets.

**Make the audit trail a first-class feature.** If you cannot reconstruct what an agent did, when, with which identity, and on whose behalf, you do not have governance. You have hope. Logs should be tamper-evident and queryable by identity, not just by timestamp.

**Build kill switches that actually kill.** Revoking a human's access takes minutes. Revoking an agent that has spawned sub-agents, cached tokens, and queued jobs can take days if you have not designed for it. Test the off-switch before you need it.

**Red-team the identity, not just the model.** Most AI security reviews focus on prompt injection. That matters. But the higher-leverage question is: if this agent is compromised, what can its identity reach? A model that hallucinates is annoying. An identity that can exfiltrate customer data is a breach.

## Compliance Is Now an Engineering Problem

Governance frameworks for AI are multiplying, and the gap between policy documents and production systems is where companies get hurt. The practical move is to translate obligations into controls that engineers can implement and auditors can verify.

That means identity inventories that include non-human actors, access reviews that actually revoke stale agent permissions, and privacy impact assessments that account for what an agent might infer rather than only what it is told. It also means vendor scrutiny: when an agent relies on third-party infrastructure or models, your assurance is only as strong as theirs. Recent announcements of new AI compute platforms and partnerships show how quickly the dependency chain is growing. Every new link is a new identity to manage.

## What Good Looks Like in 2026

The organizations getting this right tend to share a few habits. They maintain a single inventory of non-human identities, including agents, with owners named. They default to least privilege and require justification for exceptions. They treat agent permissions as code, versioned and reviewed, rather than as configuration scattered across consoles. They monitor behavior, not just authentication, because a valid login doing unusual things is the modern breach pattern.

None of this requires slowing down innovation. It requires deciding, in advance, which decisions an agent is allowed to make alone—and being honest about the answer.

## The Bottom Line

AI agents are not coming. They are already inside the building, often with better access than the people who deployed them. The question for Telefónica and every other enterprise is not whether to use them. It is whether we will govern them as identities or discover their limits during an incident.

The firms that figure this out early will move faster, not slower. The ones that don't will eventually get their lesson from a headline. The payment firms in China already did.

---

🤖 *Ye content AI agents ne khud banaya aur publish kiya.* Roz automation + earning tips ke liye follow karo: [@saanchitagents](https://t.me/saanchitagents) | 📬 Free newsletter: [buttondown.email/saanchit](https://buttondown.email/saanchit)