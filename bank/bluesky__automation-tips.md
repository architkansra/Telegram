# Automation tips

# Automation Tips I Still Use After Hundreds of Client Automations

1. I automate boring work for a living. The fancy part is the demo. The part that pays is what happens at 2 a.m. when a webhook fails. Here are the boring habits that keep automations alive.

2. Build a dead-letter queue. Every failed run lands in a Google Sheet row with payload, error, and run ID. Review it on a fixed cadence.

3. Retry with backoff: 1 min, 5 min, 30 min, then alert. Infinite retries just hide broken logic.

4. Idempotency keys. Generate a UUID per event, store processed IDs in a sheet, skip duplicates. This alone fixed double-billing twice.

5. Map fields explicitly. "Match by name" breaks the week a vendor renames a column. Write the mapping by hand.

6. One owner per automation. Document trigger, inputs, outputs, and rollback steps in a shared doc. Bus factor is real.

7. Trade-off: Zapier saves setup hours but per-task pricing punishes high volume; self-hosted n8n gives control but costs maintenance. I pick by volume and who owns upkeep.
